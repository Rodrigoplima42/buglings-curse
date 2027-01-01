# Roda os exemplos da apostila de Elixir e compara com o que está escrito depois do #.
#
# Uso: elixir conferir.exs capitulos [05 06] [--erros]
#
#     String.length("oi")      # 2                o valor, como o IO.inspect o mostra
#     IO.puts("oi")            # oi               o que aparece na tela
#     String.to_integer("oi")  # ArgumentError    o erro, com ou sem a mensagem
#     oi()                     # não compila      o que o Elixir recusa antes de rodar
#     end                      # o Elixir avisa   um módulo que compila com um aviso
#
# Uma saída de várias linhas vem inteira, em comentários, depois de uma linha em branco. Os blocos de uma seção dividem
# os nomes. Cada seção roda em um processo só dela, em uma pasta vazia.

defmodule Conferidor do
  def blocos(arquivo) do
    linhas = String.split(File.read!(arquivo), "\n") ++ ["fim"]

    {_, _, saida} =
      Enum.reduce(linhas, {"", [], []}, fn linha, {secao, bloco, saida} ->
        if String.starts_with?(linha, "    ") or (String.trim(linha) == "" and bloco != []) do
          {secao, [String.slice(linha, 4..-1//1) | bloco], saida}
        else
          codigo = bloco |> Enum.reverse() |> Enum.join("\n") |> String.trim_trailing()
          saida = if bloco == [], do: saida, else: [{secao, codigo} | saida]
          nova = if String.starts_with?(linha, "## "), do: linha |> String.split() |> Enum.at(1), else: secao
          {nova, [], saida}
        end
      end)

    Enum.reverse(saida)
  end

  # Roda os blocos de uma seção e devolve {certos, problemas, soltos, motivos}.
  def secao(codigos) do
    {:ok, tela} = StringIO.open("Ana\n20\n")
    Process.group_leader(self(), tela)
    antes = MapSet.new(:code.all_loaded(), &elem(&1, 0))
    inicio = %{certos: 0, problemas: [], soltos: [], motivos: [], nomes: [], env: Code.env_for_eval(file: "exemplo.exs"), tela: tela, lido: 0}
    fim = Enum.reduce(codigos, inicio, &bloco/2)

    for {m, arquivo} <- :code.all_loaded(), arquivo == [] or arquivo == ~c"", m not in antes, match?("Elixir." <> _, Atom.to_string(m)) do
      :code.purge(m)
      :code.delete(m)
    end

    {fim.certos, Enum.reverse(fim.problemas), Enum.reverse(fim.soltos), Enum.reverse(fim.motivos)}
  end

  defp bloco(codigo, e) do
    opcoes = [token_metadata: true, literal_encoder: fn valor, meta -> {:ok, {:__block__, meta, [valor]}} end]

    case Code.string_to_quoted_with_comments(codigo, opcoes) do
      {:error, {_, mensagem, token}} ->
        problema(e, "#{codigo}\n      não é Elixir: #{inspect(mensagem)} #{token}")

      {:ok, arvore, comentarios} ->
        linhas = String.split(codigo, "\n")
        notas = Map.new(comentarios, &{&1.line, String.replace(&1.text, ~r/^# ?/, "")})
        comandos = arvore |> comandos() |> Enum.map(&limites/1) |> juntar()
        proximos = comandos |> Enum.drop(1) |> Enum.map(&elem(&1, 0))

        {e, notas, _} =
          Enum.zip(comandos, proximos ++ [length(linhas) + 1])
          |> Enum.reduce({e, notas, ""}, &comando(&1, &2, linhas))

        %{e | soltos: Enum.reverse(Map.values(notas)) ++ e.soltos}
    end
  end

  defp comandos({:__block__, _, [_, _ | _] = lista}), do: lista
  defp comandos(um), do: [um]

  defp limites(no) do
    {_, linhas} =
      Macro.prewalk(no, [], fn
        {_, meta, _} = n, l when is_list(meta) ->
          {n, Enum.filter([meta[:line], meta[:end][:line], meta[:closing][:line], meta[:do][:line]], & &1) ++ l}

        n, l ->
          {n, l}
      end)

    Enum.min_max(linhas)
  end

  defp juntar(limites) do
    limites
    |> Enum.reduce([], fn
      {a, b}, [{c, d} | resto] when a <= d -> [{c, max(b, d)} | resto]
      par, lista -> [par | lista]
    end)
    |> Enum.reverse()
  end

  defp comando({{inicio, fim}, limite}, {e, notas, tela}, linhas) do
    trecho = linhas |> Enum.slice((inicio - 1)..(limite - 2)//1) |> Enum.join("\n") |> String.trim_trailing()
    esperado = notas[fim]
    {resposta, avisos} = Code.with_diagnostics(fn -> rodar(trecho, inicio, e) end)
    {saiu, e} = ler_tela(e)
    tela = tela <> saiu

    {e, notas, tela} =
      case resposta do
        {:erro, nome, mensagem} ->
          e = %{e | motivos: ["#{String.trim(trecho)}: #{nome} #{mensagem} #{Enum.map_join(avisos, " ", & &1.message)}" | e.motivos]}
          texto = "#{nome}: #{mensagem}"
          bom = (esperado == "não compila" and nome in ["CompileError", "TokenMissingError", "SyntaxError"]) or (esperado && String.starts_with?(texto, esperado))
          if bom, do: {certo(e), Map.delete(notas, fim), ""}, else: {problema(e, "#{trecho}\n      deu #{texto}"), notas, ""}

        {:ok, valor, nomes, env} ->
          e = %{e | nomes: nomes, env: env}
          modulo = String.starts_with?(trecho, ["defmodule", "defimpl", "defprotocol"])
          avisou = modulo and avisos != []

          cond do
            esperado == "o Elixir avisa" ->
              e = %{e | motivos: [Enum.map_join(avisos, " ", & &1.message) | e.motivos]}
              {if(avisou, do: certo(e), else: problema(e, "#{trecho}\n      não avisou")), Map.delete(notas, fim), tela}

            avisou ->
              {problema(e, "#{trecho}\n      avisou: #{hd(avisos).message}"), notas, tela}

            esperado ->
              obtido = if saiu == "", do: inspect(valor), else: String.trim_trailing(tela)
              e = certo(e)
              e = if obtido == esperado, do: e, else: problema(e, "#{trecho}\n      escrito: #{esperado}\n      obtido:  #{obtido}")
              {e, Map.delete(notas, fim), if(saiu == "", do: tela, else: "")}

            true ->
              {e, notas, tela}
          end
      end

    # Depois do comando, uma linha em branco e a saída inteira, em comentários.
    tudo = Stream.iterate(fim + 2, &(&1 + 1)) |> Enum.take_while(&(&1 < limite and notas[&1] != nil and String.starts_with?(Enum.at(linhas, &1 - 1), "#")))

    if tudo == [] do
      {e, notas, tela}
    else
      escrito = Enum.map(tudo, &notas[&1])
      obtido = tela |> String.trim_trailing("\n") |> String.split("\n") |> Enum.map(&String.trim_trailing/1)
      e = %{e | certos: e.certos + length(tudo)}
      e = if escrito == obtido, do: e, else: problema(e, "#{trecho}\n      saída escrita: #{inspect(escrito)}\n      obtida:        #{inspect(obtido)}")
      {e, Map.drop(notas, tudo), ""}
    end
  end

  defp rodar(trecho, linha, e) do
    arvore = Code.string_to_quoted!(trecho, file: "exemplo.exs", line: linha)
    {valor, nomes, env} = Code.eval_quoted_with_env(arvore, e.nomes, e.env)
    {:ok, valor, nomes, env}
  rescue
    erro -> {:erro, inspect(erro.__struct__), Exception.message(erro)}
  catch
    tipo, motivo -> {:erro, "#{tipo}", inspect(motivo)}
  end

  defp ler_tela(e) do
    {_, tudo} = StringIO.contents(e.tela)
    {binary_part(tudo, e.lido, byte_size(tudo) - e.lido), %{e | lido: byte_size(tudo)}}
  end

  defp certo(e), do: %{e | certos: e.certos + 1}
  defp problema(e, texto), do: %{e | problemas: [texto | e.problemas]}
end

Logger.configure(level: :none)
:logger.set_primary_config(:level, :none)
Code.put_compiler_option(:ignore_module_conflict, true)

{opcoes, [pasta | quais]} = Enum.split_with(System.argv(), &(&1 == "--erros"))

arquivos =
  Path.wildcard(Path.join(Path.expand(pasta), "*.md"))
  |> Enum.filter(fn a -> quais == [] or Enum.any?(quais, &String.starts_with?(Path.basename(a), &1)) end)

temporaria = Path.join(System.tmp_dir!(), "conferir-elixir-#{System.os_time()}")

totais =
  for {[{secao, _} | _] = lista, i} <- arquivos |> Enum.flat_map(&Conferidor.blocos/1) |> Enum.chunk_by(&elem(&1, 0)) |> Enum.with_index() do
    vazia = Path.join(temporaria, "#{i}")
    File.mkdir_p!(vazia)
    File.cd!(vazia)
    eu = self()
    {pid, ref} = spawn_monitor(fn -> send(eu, {:pronto, Conferidor.secao(Enum.map(lista, &elem(&1, 1)))}) end)

    {certos, problemas, soltos, motivos} =
      receive do
        {:pronto, resultado} -> resultado
        {:DOWN, ^ref, :process, ^pid, motivo} -> {0, ["a seção inteira caiu: #{inspect(motivo)}"], [], []}
      after
        60_000 -> {0, ["a seção não terminou em 60 segundos"], [], []}
      end

    Process.demonitor(ref, [:flush])
    for p <- problemas, do: IO.puts("seção #{secao}: #{p}\n")
    for s <- soltos, do: IO.puts("seção #{secao}: comentário comum, não conferido: #{s}")
    if opcoes != [], do: for(m <- motivos, do: IO.puts("seção #{secao}: #{m}"))
    {length(lista), certos, length(problemas)}
  end

File.cd!("/")
File.rm_rf!(temporaria)
soma = fn n -> totais |> Enum.map(&elem(&1, n)) |> Enum.sum() end
IO.puts("#{soma.(0)} blocos de código, #{soma.(1)} resultados conferidos, #{soma.(2)} problemas")
System.halt(if soma.(2) == 0, do: 0, else: 1)
