class Conta < ApplicationRecord
  has_secure_password
  has_many :passagens
end
