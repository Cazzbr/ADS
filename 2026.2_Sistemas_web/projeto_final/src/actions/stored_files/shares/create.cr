class StoredFiles::Shares::Create < BrowserAction
  post "/stored_files/:stored_file_id/shares" do
    stored_file = StoredFileQuery.new.owned_by(current_user).find(stored_file_id)
    CreateShare.create(params, stored_file: stored_file) do |operation, _|
      if operation.saved?
        flash.success = "Arquivo compartilhado com sucesso!"
        redirect to: Index.with(stored_file_id)
      else
        flash.failure = "Não foi possível compartilhar o arquivo"
        html IndexPage,
          stored_file: stored_file,
          operation: operation,
          shares: ShareQuery.new.is_file_shared(stored_file).preload_shared_with
      end
    end
  end
end
