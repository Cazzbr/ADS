class Folders::Create < BrowserAction
  post "/folders" do
    SaveFolder.create(params, owner_id: current_user.id) do |operation, _|
      if operation.saved?
        flash.success = "Pasta criada com sucesso!"
        redirect to: Folders::Index
      else
        flash.failure = "Não foi possível criar a pasta"
        html Folders::IndexPage, operation: operation, folders: FolderQuery.new.root_of(current_user), files: StoredFileQuery.new.root_of(current_user), upload_operation: UploadStoredFile.new(owner: current_user)
      end
    end
  end
end
