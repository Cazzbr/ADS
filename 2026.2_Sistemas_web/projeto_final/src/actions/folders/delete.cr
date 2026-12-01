class Folders::Delete < BrowserAction
  delete "/folders/:folder_id" do
    folder = FolderQuery.new.owned_by(current_user).find(folder_id)
    DeleteFolder.delete(folder) do |operation, deleted_folder|
      # deleted_folder é nil se falhou
      if operation.deleted?
        flash.success = "Pasta removida com sucesso!"
      else
        flash.failure = "Não foi possível remover a pasta"
      end
      redirect to: Folders::Index
    end
  end
end
