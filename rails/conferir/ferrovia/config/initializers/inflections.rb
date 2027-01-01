ActiveSupport::Inflector.inflections(:en) do |regra|
  { "conta" => "contas", "maquinista" => "maquinistas", "trem" => "trens", "vagao" => "vagoes", "estacao" => "estacoes", "passagem" => "passagens", "viagem" => "viagens", "sessao" => "sessoes", "perfil" => "perfis" }.each { |um, varios| regra.irregular um, varios }
end
