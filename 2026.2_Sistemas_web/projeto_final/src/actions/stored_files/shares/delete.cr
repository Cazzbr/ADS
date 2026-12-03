class StoredFiles::Shares::Delete < BrowserAction
  delete "/stored_files/:stored_file_id/shares/:share_id" do
    stored_file = StoredFileQuery.new.owned_by(current_user).find(stored_file_id)
    share = ShareQuery.new.is_file_shared(stored_file).find(share_id)
    DeleteShare.delete(share) do |operation, _|
      if operation.deleted?
        flash.success = "Compartilhamento removido com sucesso!"
      else
        flash.failure = "Não foi possível remover o compartilhamento do arquivo"
      end
      redirect to: Index.with(stored_file_id)
    end
  end
end
