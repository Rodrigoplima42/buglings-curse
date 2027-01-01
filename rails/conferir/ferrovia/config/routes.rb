Rails.application.routes.draw do
  root "trens#index"
  get "/exemplo", to: "exemplo#rodar"
  get "/mapa", to: "estacoes#mapa", as: :mapa
  get "/sobre", to: "estacoes#mapa"
  resources :trens
  resources :estacoes
  resources :vagoes
  resources :passageiros
  resources :passagens
  resources :viagens
  get "/entrar", to: "sessoes#new", as: :entrar
  post "/entrar", to: "sessoes#create"
  delete "/sair", to: "sessoes#destroy"
  get "/cabine", to: "cabine#show"
end
