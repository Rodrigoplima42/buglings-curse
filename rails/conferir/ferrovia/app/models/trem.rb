class Trem < ApplicationRecord
  belongs_to :maquinista, optional: true
  has_many :vagoes
  has_many :passagens

  def lotado? = vagas.zero?
  def calcular_horarios = ["8h", "14h"]
end
