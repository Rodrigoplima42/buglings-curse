class EstacoesController < ApplicationController
  def index = @estacoes = Estacao.order(:nome)
  def mapa = @estacoes = Estacao.order(:nome)
end
