require "rails"
require "active_record/railtie"
require "action_controller/railtie"
require "action_view/railtie"
require "action_mailer/railtie"
require "active_job/railtie"
require "turbo-rails"
require "bcrypt"
require "net/http"

# Quem decide a hora de carregar o app de novo é a conferência, e não a mudança de um arquivo.
class SemVigia
  def initialize(*, **, &bloco) = @bloco = bloco
  def updated? = false
  def execute = @bloco&.call
  def execute_if_updated = false
end

class Ferrovia < Rails::Application
  config.root = File.expand_path("..", __dir__)
  config.load_defaults 8.1
  config.eager_load = false
  config.enable_reloading = true
  config.file_watcher = SemVigia
  config.consider_all_requests_local = false
  config.secret_key_base = "so-para-conferir-" * 4
  config.i18n.default_locale = :"pt-BR"
  config.logger = Logger.new(File::NULL)
  config.cache_store = :memory_store
  config.hosts.clear
  config.active_record.migration_error = false
  config.action_mailer.delivery_method = :test
  config.action_mailer.default_url_options = { host: "ferrovia.com" }
  config.action_controller.allow_forgery_protection = false
end
Rails.application.initialize!

# Um job que vai para a fila roda na hora, mesmo que tenha sido marcado para depois.
ActiveJob::Base.queue_adapter = ActiveJob::QueueAdapters::TestAdapter.new.tap { it.perform_enqueued_jobs = it.perform_enqueued_at_jobs = true }
ActiveModel::SecurePassword.min_cost = true
