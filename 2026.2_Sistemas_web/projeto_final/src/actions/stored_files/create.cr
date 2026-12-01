class StoredFiles::Create < BrowserAction
  post "/stored_files" do
    UploadStoredFile.create(params, owner: current_user) do |operation, _|
      if operation.saved?
        flash.success = "Arquivo carregado com sucesso!"
        redirect to: Folders::Index
      else
        flash.failure = "Erro ao carregar o arquivo!"
        html Folders::IndexPage, operation: SaveFolder.new, folders: FolderQuery.new.root_of(current_user), files: StoredFileQuery.new.root_of(current_user), upload_operation: operation
      end
    end
  end
end
