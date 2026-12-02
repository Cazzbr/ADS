class Folders::Create < BrowserAction
  include FolderListing

  post "/folders" do
    SaveFolder.create(params, owner_id: current_user.id) do |operation, _|
      if operation.saved?
        flash.success = "Pasta criada com sucesso!"
        redirect to: Folders::Index
      else
        flash.failure = "Não foi possível criar a pasta"
        render_listing(nil, operation: operation)
      end
    end
  end
end
