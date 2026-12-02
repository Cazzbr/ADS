class StoredFiles::Create < BrowserAction
  include FolderListing

  post "/stored_files" do
    UploadStoredFile.create(params, owner: current_user) do |operation, _|
      if operation.saved?
        flash.success = "Arquivo carregado com sucesso!"
        redirect to: Folders::Index
      else
        flash.failure = "Erro ao carregar o arquivo!"
        render_listing(folder: nil, upload_operation: operation)
      end
    end
  end
end
