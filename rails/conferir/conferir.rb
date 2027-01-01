# Confere os exemplos da apostila de Rails em um app de verdade, a ferrovia, que está em ferrovia/.
#
# Uso: ruby conferir.rb <pasta temporária> capitulos [05 06]
#
# Cada seção roda em um processo separado, sobre uma cópia limpa do app e do banco:
#
#   um código sem nome         é do console: o # diz o valor da linha, como na apostila de Ruby
#   [em app/models/trem.rb]    o código seguinte vai naquele arquivo. Se for só um trecho, é somado à classe que já existe
#   [em uma action]            roda em um pedido. Dois jeitos de responder, um embaixo do outro, rodam em pedidos separados
#   [em uma página]            é desenhado, com @trem, trem e @trens. Um HTML logo depois é comparado com o que saiu
#   [em uma migration]         muda o banco
#   [usa]                      roda antes, e não aparece na apostila
#   [confere]                  cada linha tem de ser verdadeira, e também não aparece
#   [tabela trens]             troca o que há na tabela
#
# No console, um resultado que não cabe na linha fica sozinho na de baixo.
# Nos códigos que têm um lugar, os comentários são explicações, e não resultados.
require "fileutils"
require "open3"
require_relative "../../ruby/conferir/conferir"

temporaria, pasta, *quais = ARGV
ARGV.clear
ORIGEM = "#{__dir__}/ferrovia"
APP = "#{File.realpath(temporaria)}/ferrovia"
BANCO = "#{temporaria}/limpo.sqlite3"

def app_limpo
  FileUtils.rm_rf(APP)
  FileUtils.cp_r(ORIGEM, APP)
  FileUtils.cp(BANCO, "#{APP}/ferrovia.sqlite3") if File.exist?(BANCO)
end

app_limpo
Dir.chdir(APP)
ENV["RAILS_ENV"] = "development"
require "#{APP}/config/environment"
require "action_dispatch/testing/integration"
require "minitest"
ActiveRecord::Schema.verbose = ActiveRecord::Migration.verbose = false
load "#{APP}/config/tabelas.rb"
Rails.application.reload_routes!
ActiveRecord::Base.connection_handler.clear_all_connections!
FileUtils.cp("#{APP}/ferrovia.sqlite3", BANCO)

ROTAS = File.readlines("#{APP}/config/routes.rb", chomp: true)[1...-1]
Resposta = Struct.new(:codigo, :corpo, :endereco_novo, :params, :consultas)

# [(tipo, lugar, texto)] de cada seção
def pecas(arquivo)
  secao, lugar, saida = nil, nil, Hash.new { |h, k| h[k] = [] }
  File.read(arquivo, encoding: "UTF-8").split(/\n\s*\n/).each do |trecho|
    trecho = trecho.delete_prefix("\n").chomp
    if trecho.start_with?("## ")
      secao = trecho.split[1]
    elsif trecho =~ /\A\[em ([^\]]+)\]\z/
      lugar = $1
      next
    elsif trecho.start_with?("    ")
      codigo = trecho.lines(chomp: true).map { it[4..] || "" }.join("\n")
      ultimo = saida[secao].last
      # Um código com uma linha em branco no meio é um só. O que os divide é um texto, um lugar ou um [separa].
      !lugar && ultimo && ultimo[3] == :aberto ? ultimo[2] << "\n\n" << codigo : saida[secao] << [:codigo, lugar, codigo, :aberto]
      lugar = nil
      next
    elsif trecho =~ /\A\[(usa|confere)\]\n/
      saida[secao] << [$1.to_sym, nil, $']
    elsif trecho =~ /\A\[tabela (\w+)\]\n/
      saida[secao] << [:tabela, $1, $']
    end
    saida[secao].last[3] = :fechado if secao && saida[secao].any?
  end
  saida
end

# O que se pode chamar em um exemplo do console: os ajudantes das páginas, as rotas e o que a conferência usa.
class Console
  attr_accessor :ultima

  def escopo = binding
  def respond_to_missing?(*) = true

  def method_missing(nome, ...)
    pagina = contexto
    pagina.respond_to?(nome) ? pagina.public_send(nome, ...) : super
  end

  def contexto
    controller = ApplicationController.new
    controller.request = ActionDispatch::TestRequest.create("HTTP_HOST" => "ferrovia.com")
    controller.view_context
  end

  def visitar(caminho) = enviar(:get, caminho)

  def enviar(verbo, caminho, formato: nil, **dados)
    @sessao ||= ActionDispatch::Integration::Session.new(Rails.application).tap { it.host! "ferrovia.com" }
    $consultas = 0
    @sessao.public_send(verbo, caminho, params: dados, headers: formato == :turbo ? { "Accept" => "text/vnd.turbo-stream.html, text/html" } : {})
    erro = @sessao.request.env["action_dispatch.exception"]
    raise erro if erro && @sessao.response.status >= 500
    @ultima = Resposta.new(@sessao.response.status, @sessao.response.body, @sessao.response.location, @sessao.controller&.params, $consultas)
  end

  # As actions que só o último trecho de rotas criou para um controller.
  def rotas_de(controller)
    rotas = ActionDispatch::Routing::RouteSet.new
    rotas.draw { eval($rotas_do_exemplo) }
    rotas.routes.select { it.defaults[:controller] == controller }.map { it.defaults[:action] }.uniq.sort
  end

  def inflexoes_de_fabrica!
    ActiveSupport::Inflector.inflections(:en).clear
    load "#{Gem.loaded_specs["activesupport"].full_gem_path}/lib/active_support/inflections.rb"
  end
end

class ConferidorDeRails < Conferidor
  def initialize
    @console = Console.new
    super(@console.escopo)
    @trechos = []
  end

  # Um HTML aparece sem as aspas do texto.
  def mostrar(valor) = valor.is_a?(ActiveSupport::SafeBuffer) && valor.include?("<") ? valor.to_s : valor.inspect

  def peca(tipo, lugar, texto)
    case tipo
    when :usa then @escopo.eval(texto)
    when :confere then texto.lines(chomp: true).each { verdade(it) }
    when :tabela then encher(lugar, texto)
    else
      if lugar then em(lugar, texto)
      elsif texto.start_with?("$ ") then nil
      elsif texto.start_with?("<") then comparar_html(texto)
      else conferir(texto)
      end
    end
  rescue Exception => erro
    @problemas << "#{lugar || tipo}: #{texto}\n      deu #{erro.class}: #{erro.message.lines.first(4).join}      #{erro.backtrace&.find { it.include?(APP) || it.include?("conferir.rb") }}"
  end

  # Um resultado que não cabe na linha vai na de baixo. Para conferir, ele volta para o fim do comando.
  def conferir(codigo) = super(codigo.gsub(/^(\S[^#\n]*)\n{1,2}(# \S.*)$/, '\1 \2'))

  def verdade(linha)
    valor = @escopo.eval(linha)
    # Uma linha sem comparação só prepara a seguinte.
    return if linha !~ /==|\?/
    valor == true ? @certos += 1 : @problemas << "não é verdade: #{linha}\n      veio #{@console.ultima&.then { "#{it.codigo} #{it.endereco_novo} #{it.corpo.to_s[0, 900]}" }}"
  end

  def encher(nome, texto)
    cabecalho, *linhas = texto.lines(chomp: true).map { it.split("|").map(&:strip) }
    classe = nome.classify.constantize
    classe.delete_all
    linhas.each { |l| classe.new(cabecalho.zip(l.map { it unless it == "NULL" }).to_h).save!(validate: false) }
  end

  def em(lugar, codigo)
    case lugar
    when "uma action" then action(codigo)
    when "uma página" then @html = pagina(codigo)
    when "um formulário" then pagina("<%= form_with model: @trem do |f| %>#{codigo}<% end %>")
    when "uma migration" then migrar { ActiveRecord::Migration[8.1].new.instance_eval(codigo) }
    when /\Adb\/migrate/ then migrar { eval(codigo, TOPLEVEL_BINDING); Object.const_get(codigo[/class (\w+)/, 1]).migrate(:up) }
    when "config/routes.rb" then rotear(codigo)
    when /\.yml\z/ then YAML.load(codigo).each { |lingua, textos| I18n.backend.store_translations(lingua, textos) }
    when /\.js\z/ then javascript(codigo)
    when /\Aconfig\/.*\.rb\z/ then eval(codigo, TOPLEVEL_BINDING)
    when /\Atest\// then testar(lugar, codigo)
    when /\.erb\z/ then view(lugar, codigo)
    when /\Aapp\/\w+\/.*\.rb\z/ then classe(lugar, codigo)
    else raise "não sei conferir um código em #{lugar}"
    end
    @certos += 1
  end

  def guardar(lugar, codigo)
    FileUtils.mkdir_p(File.dirname("#{APP}/#{lugar}"))
    File.write("#{APP}/#{lugar}", "#{codigo}\n")
  end

  def classe(lugar, codigo)
    nome = File.basename(lugar, ".rb").camelize
    if codigo =~ /\A(class|module) /
      raise "a classe devia se chamar #{nome}" unless codigo =~ /\A(?:class|module) #{nome}\b/
      guardar(lugar, codigo)
      @trechos.reject! { |onde, _| onde == nome }
      Rails.application.reloader.reload!
      rotear($rotas_do_exemplo) if $rotas_do_exemplo
      @trechos.each { |onde, texto| onde.constantize.class_eval(texto) }
    else
      @trechos << [nome, codigo]
      nome.constantize.class_eval(codigo)
    end
    nome.constantize
  end

  def migrar
    yield
    ActiveRecord::Base.connection_pool.schema_cache.clear!
    ActiveRecord::Base.connection_pool.with_connection(&:clear_cache!)
    ActiveRecord::Base.descendants.each(&:reset_column_information)
  end

  # As rotas do exemplo vêm antes, e as do app, depois, menos as que têm o mesmo nome.
  def rotear(codigo)
    $rotas_do_exemplo = codigo
    Rails.application.routes.draw do
      eval(codigo)
      ROTAS.each { |linha| eval(linha) rescue ArgumentError }
    end
  end

  def javascript(codigo)
    saida, estado = Open3.capture2e("node", "--check", "--input-type=module", "-", stdin_data: codigo)
    raise "não é JavaScript: #{saida}" unless estado.success?
  end

  def testar(lugar, codigo)
    guardar(lugar, codigo)
    $LOAD_PATH.unshift("#{APP}/test")
    antes = Minitest::Runnable.runnables.dup
    load "#{APP}/#{lugar}"
    Minitest.seed ||= 1
    resultados = (Minitest::Runnable.runnables - antes).flat_map { |c| c.runnable_methods.map { |m| c.new(m).run } }
    raise "nenhum teste" if resultados.empty?
    resultados.each { |r| raise r.failures.first.message if r.failures.any? || r.assertions.zero? }
  end

  def view(lugar, codigo)
    ruby = ActionView::Template::Handlers::ERB.erb_implementation.new(codigo, escape: false, trim: true).src
    resposta = Prism.parse(ruby, partial_script: true)
    raise "não é ERB: #{resposta.errors.first.message}" if resposta.failure?
    guardar(lugar, codigo)
    ActionView::LookupContext::DetailsKey.clear
  end

  def pagina(codigo)
    corpo = nil
    trem = Trem.find_by(id: 1) || Trem.first
    trens = @escopo.receiver.instance_variable_get(:@trens) || Trem.order(:id)
    File.write("#{APP}/app/views/exemplo/pagina.html.erb", codigo)
    ActionView::LookupContext::DetailsKey.clear
    corpo = ApplicationController.renderer.render(template: "exemplo/pagina", layout: false, assigns: { trem: trem, trens: trens }, locals: { trem: trem })
    @console.ultima = Resposta.new(200, corpo, nil, nil, 0)
    corpo
  end

  def comparar_html(escrito)
    limpo = ->(h) { h.gsub(/<!--.*?-->/m, "").gsub(/\s+/, " ").gsub("> ", ">").gsub(" <", "<").strip }
    raise "não há página antes deste HTML" unless @html
    limpo[escrito] == limpo[@html] ? @certos += 1 : @problemas << "a página não bate\n      escrito: #{limpo[escrito]}\n      saiu:    #{limpo[@html]}"
    @html = nil
  end

  PARAMETROS = { id: 99, cor: "azul", ordem: "vagas", busca: "nor%", item: 4, assento: "1A", passageiro: { nome: "Lia", idade: 30 } }.freeze

  def action(codigo)
    $codigo_da_action = codigo
    @console.enviar(:get, "/exemplo", **PARAMETROS)
  rescue AbstractController::DoubleRenderError
    linhas = codigo.lines
    Prism.parse(codigo).value.statements.body.each do |no|
      $codigo_da_action = linhas[(no.location.start_line - 1)..(no.location.end_line - 1)].join
      @console.enviar(:get, "/exemplo", **PARAMETROS)
    end
  end
end

ActiveSupport::Notifications.subscribe("sql.active_record") do |*, dados|
  $consultas += 1 if $contando && !dados[:cached] && dados[:name] != "SCHEMA" && dados[:sql].start_with?("SELECT")
end
$consultas = 0

arquivos = Dir["#{File.expand_path(pasta, __dir__)}/*.md"].sort
arquivos.select! { |a| quais.any? { File.basename(a).start_with?(it) } } unless quais.empty?
abort "nenhum capítulo em #{pasta}" if arquivos.empty?

totais = arquivos.flat_map { pecas(it).to_a }.map do |secao, lista|
  app_limpo
  leitura, escrita = IO.pipe(binmode: true)
  filho = fork do
    leitura.close
    Dir.chdir(APP)
    conferidor = ConferidorDeRails.new
    lista.each { |tipo, lugar, texto| conferidor.peca(tipo, lugar, texto) }
    escrita.write Marshal.dump([conferidor.certos, conferidor.problemas.map(&:to_s), conferidor.soltos.map(&:to_s)])
    escrita.close
    exit!(0)
  end
  escrita.close
  certos, problemas, soltos = Marshal.load(leitura.read)
  Process.wait(filho)
  problemas.each { puts "seção #{secao}: #{it}\n\n" }
  soltos.each { puts "seção #{secao}: comentário comum, não conferido: #{it}" }
  [lista.count { it[0] == :codigo }, certos, problemas.size]
end
blocos, certos, ruins = totais.transpose.map(&:sum)
puts "Rails #{Rails.version}: #{blocos} blocos de código, #{certos} resultados conferidos, #{ruins} problemas"
exit(ruins.zero?)
