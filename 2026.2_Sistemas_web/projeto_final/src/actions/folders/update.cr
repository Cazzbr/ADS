class Folders::Update < BrowserAction
  put "/folders/:folder_id" do
    folder = FolderQuery.new.owned_by(current_user).find(folder_id)
    SaveFolder.update(folder, params) do |operation, updated_folder|
      if operation.saved?
        flash.success = "Pasta atualizada com sucesso!"
        redirect to: Folders::Index
      else
        flash.failure = "Não foi possível atualizar a pasta"
        html EditPage, operation: operation, folder: folder
      end
    end
  end
end
