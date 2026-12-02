class Folders::Create < BrowserAction
  include FolderListing

  post "/folders" do
    CreateFolder.create(params, owner: current_user) do |operation, _|
      if operation.saved?
        flash.success = "Pasta criada com sucesso!"
        redirect to: folder_route(operation.parent_id.value)
      else
        flash.failure = "Não foi possível criar a pasta"
        render_listing(folder: find_folder(operation.parent_id.value), operation: operation)
      end
    end
  end
end
