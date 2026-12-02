class StoredFiles::Create < BrowserAction
  include FolderListing

  post "/stored_files" do
    UploadStoredFile.create(params, owner: current_user) do |operation, _|
      if operation.saved?
        flash.success = "Arquivo carregado com sucesso!"
        redirect to: redirect_to_folder(operation.folder_id.value)
      else
        flash.failure = "Erro ao carregar o arquivo!"
        render_listing(folder: find_folder(operation.folder_id.value), upload_operation: operation)
      end
    end
  end
end
