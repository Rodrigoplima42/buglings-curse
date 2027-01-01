class ApplicationController < ActionController::Base
  helper_method :conta_atual

  private

  def conta_atual
    @conta_atual ||= Conta.find_by(id: session[:conta_id])
  end

  def exigir_login
    redirect_to entrar_path unless conta_atual
  end
end
