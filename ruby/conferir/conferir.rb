# Roda os exemplos da apostila de Ruby e compara com o que está escrito depois do #.
#
# Uso: ruby conferir.rb capitulos [05 06] [--erros]
#
#     "oi".size            # 2                   o valor, como o p o mostra
#     puts "oi"            # oi                  o que aparece na tela
#     Integer("oi")        # ArgumentError       a exceção, com ou sem a mensagem
#     if x = = 1           # erro de sintaxe     o que o Ruby nem começa a rodar
#
# Uma saída de várias linhas vem inteira, em comentários, depois de uma linha em branco. Os blocos de uma seção dividem
# os nomes, e cada seção roda em um processo separado, em uma pasta vazia.
require "prism"
require "stringio"
require "tmpdir"
require "timeout"

def blocos(arquivo)
  secao, bloco, saida = "", [], []
  [*File.readlines(arquivo, chomp: true, encoding: "UTF-8"), "fim"].each do |linha|
    if linha.start_with?("    ") || (linha.strip.empty? && !bloco.empty?)
      bloco << (linha[4..] || "")
      next
    end
    saida << [secao, bloco.join("\n").rstrip] unless bloco.empty?
    bloco = []
    secao = linha.split[1] if linha.start_with?("## ")
  end
  saida
end

class Conferidor
  attr_reader :certos, :recusas, :problemas, :soltos, :motivos

  def initialize(escopo)
    @escopo = escopo
    @certos = @recusas = 0
    @problemas, @soltos, @motivos = [], [], []
  end

  # As linhas com erro de sintaxe saem do programa, e cada uma é conferida sozinha.
  def tirar_recusadas(codigo)
    codigo.lines(chomp: true).map do |linha|
      next linha unless linha =~ /\s*# erro de sintaxe$/
      resposta = Prism.parse($`)
      resposta.failure? ? (@recusas += 1; @motivos << "#{$`.strip}: #{resposta.errors.first.message}") : @problemas << "#{$`.strip}\n      o Ruby aceitou"
      ""
    end.join("\n")
  end

  def conferir(codigo)
    codigo = tirar_recusadas(codigo)
    arvore = Prism.parse(codigo)
    return @problemas << "#{codigo}\n      não é Ruby: #{arvore.errors.first.message}" if arvore.failure?

    linhas = codigo.lines(chomp: true)
    notas = arvore.comments.to_h { [it.location.start_line, it.slice.sub(/\A# ?/, "")] }
    comandos = arvore.value.statements.body.map { [it.location.start_line, it.location.end_line] }
    comandos = comandos.each_with_object([]) { |(a, b), l| l.any? && a <= l.last[1] ? l.last[1] = [b, l.last[1]].max : l << [a, b] }
    tela = +""
    comandos.each_with_index do |(inicio, fim), i|
      limite = comandos[i + 1]&.first || linhas.size + 1
      trecho = linhas[(inicio - 1)...(limite - 1)].join("\n")
      saiu, valor, erro = rodar(trecho, inicio)
      tela << saiu
      esperado = notas[fim]
      if erro
        texto = "#{erro.class}: #{erro.message}"
        esperado && texto.start_with?(esperado) ? (notas.delete(fim); @certos += 1) : @problemas << "#{trecho}\n      deu #{texto}"
        tela = +""
      elsif esperado
        notas.delete(fim)
        @certos += 1
        obtido = saiu.empty? ? mostrar(valor) : tela.lines(chomp: true).last.to_s.rstrip
        obtido = tela.chomp if saiu.lines.size > 1
        @problemas << "#{trecho}\n      escrito: #{esperado}\n      obtido:  #{obtido}" if obtido != esperado
        tela = +"" unless saiu.empty?
      end
      (inicio..fim).each do |n|
        next unless notas[n] && linhas[n - 1] =~ /\b(puts|print|p)\b/
        @certos += 1
        texto = notas.delete(n)
        @problemas << "#{linhas[n - 1].strip}\n      saiu: #{saiu.inspect}" unless saiu.lines(chomp: true).map(&:rstrip).include?(texto)
      end
      n, tudo = fim + 2, []
      while n < limite && notas[n] && linhas[n - 1].start_with?("#")
        tudo << notas.delete(n)
        n += 1
      end
      next if tudo.empty?
      @certos += tudo.size
      obtido = tela.lines(chomp: true).map(&:rstrip)
      @problemas << "saída do bloco\n      escrito: #{tudo}\n      obtido:  #{obtido}" if obtido != tudo
      tela = +""
    end
    @soltos.concat(notas.values)
  end

  def mostrar(valor) = valor.inspect

  def rodar(trecho, linha)
    $stdout = StringIO.new
    valor = Timeout.timeout(10) { eval(trecho, @escopo, "exemplo", linha) }
    [$stdout.string, valor, nil]
  rescue Exception => erro
    [$stdout.string, nil, erro]
  ensure
    $stdout = STDOUT
  end
end

return unless $PROGRAM_NAME == __FILE__ # a conferência de Rails usa só as classes

mostrar_erros = ARGV.delete("--erros")
pasta, *quais = ARGV
arquivos = Dir[File.join(File.expand_path(pasta), "*.md")].sort
arquivos.select! { |a| quais.any? { File.basename(a).start_with?(it) } } unless quais.empty?
ARGV.clear
secoes = arquivos.flat_map { blocos(it) }.group_by(&:first)

totais = secoes.map do |secao, lista|
  leitura, escrita = IO.pipe
  filho = fork do
    leitura.close
    $stdin = StringIO.new("Ana\n20\n")
    conferidor = Conferidor.new(TOPLEVEL_BINDING.dup)
    Dir.mktmpdir { |vazia| Dir.chdir(vazia) { lista.each { |_, codigo| conferidor.conferir(codigo) } } }
    escrita.write Marshal.dump([conferidor.certos, conferidor.recusas, conferidor.problemas, conferidor.soltos, conferidor.motivos])
    escrita.close
    exit!(0)
  end
  escrita.close
  certos, recusas, problemas, soltos, motivos = Marshal.load(leitura.read)
  Process.wait(filho)
  problemas.each { puts "seção #{secao}: #{it}\n\n" }
  soltos.each { puts "seção #{secao}: comentário comum, não conferido: #{it}" }
  motivos.each { puts "seção #{secao}: #{it}" } if mostrar_erros
  [certos, recusas, problemas.size]
end
certos, recusas, ruins = totais.transpose.map(&:sum)
puts "#{secoes.values.sum(&:size)} blocos de código, #{certos} resultados conferidos, #{recusas} erros de sintaxe, #{ruins} problemas"
exit(ruins.zero?)
