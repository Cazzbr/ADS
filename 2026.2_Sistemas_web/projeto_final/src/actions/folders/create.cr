class Folders::Create < BrowserAction
  post "/folders" do
    SaveFolder.create(params, owner_id: current_user.id) do |operation, folder|
      if operation.saved?
        flash.success = "Pasta criada com sucesso!"
        redirect to: Folders::Index
      else
        flash.failure = "Não foi possível criar a pasta"
        html IndexPage, operation: operation, folders: FolderQuery.new.root_of(current_user)
      end
    end
  end
end
