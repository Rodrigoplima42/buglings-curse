class TrensController < ApplicationController
  def index = @trens = Trem.order(:nome)
  def show = @trem = Trem.find(params[:id])
  def new = @trem = Trem.new
  def edit = @trem = Trem.find(params[:id])

  def create
    @trem = Trem.new(params.expect(trem: [:nome, :vagas]))
    @trem.save ? redirect_to(@trem) : render(:new, status: :unprocessable_content)
  end
end
