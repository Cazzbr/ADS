class StoredFiles::Delete < BrowserAction
  delete "/stored_files/:stored_file_id" do
    stored_file = StoredFileQuery.new.owned_by(current_user).find(stored_file_id)
    DeleteStoredFile.delete(stored_file) do |operation, deleted_file|
      if operation.deleted?
        flash.success = "Arquivo #{deleted_file.name} deletado com sucesso!"
      else
        flash.failure = "Não foi possível remover o arquivo: #{deleted_file.name}"
      end
      redirect to: Folders::Index
    end
  end
end
