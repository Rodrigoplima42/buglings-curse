class Passagem < ApplicationRecord
  belongs_to :trem, optional: true
  belongs_to :passageiro, optional: true
  belongs_to :conta, optional: true
end
