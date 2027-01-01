ActiveRecord::Schema.define do
  create_table :trens do |t|
    t.string :nome, :cor, :cidade, :sigla, :placa
    t.integer :vagas
    t.integer :estado, default: 0, null: false
    t.decimal :preco, precision: 8, scale: 2
    t.references :maquinista
    t.datetime :aposentado_em, :parte_em, :limpo_em
    t.timestamps
  end
  create_table(:vagoes) { |t| t.integer :numero; t.string :cor; t.references :trem }
  create_table(:maquinistas) { |t| t.string :nome }
  create_table(:passageiros) { |t| t.string :nome, :email; t.integer :idade; t.boolean :admin, default: false, null: false; t.timestamps }
  create_table :passagens do |t|
    t.references :trem, :passageiro, :conta
    t.string :assento, :motivo
    t.boolean :cancelada, default: false, null: false
    t.decimal :preco, precision: 8, scale: 2
    t.integer :quantidade, default: 1, null: false
    t.timestamps
  end
  create_table(:contas) { |t| t.string :nome, :email, :password_digest; t.decimal :saldo, precision: 8, scale: 2, default: 0; t.boolean :maquinista, default: false, null: false }
  create_table(:viagens) { |t| t.date :partida, :chegada; t.references :origem }
  # A seção 20 cria a tabela de estações com uma migration. As outras já a encontram.
  create_table(:estacoes) { |t| t.string :nome }
end

[["Norte", "azul", "Bauru", 40], ["Sul", "verde", "Bauru", 20], ["Expresso", "azul", "Santos", 60], ["Litoral", nil, "Santos", 10]].each do |nome, cor, cidade, vagas|
  Trem.create!(nome:, cor:, cidade:, vagas:)
end
Estacao.create!(nome: "Bauru")
