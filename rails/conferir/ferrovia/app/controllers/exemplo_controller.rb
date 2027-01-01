# Roda um código que a apostila diz ser "de uma action".
class ExemploController < ApplicationController
  def rodar
    @trem = Trem.find_by(id: 1)
    @passagem = Passagem.create!(assento: "1A", conta: conta_atual)
    $contando = true
    eval($codigo_da_action)
    $contando = false
    head :ok unless performed?
  ensure
    $contando = false
  end

  private

  def conta_atual = @conta_atual ||= Conta.create!(nome: "Lia", email: "lia@trem.com", password: "x")
end
