class Folders::Edit < BrowserAction
  get "/folders/:folder_id/edit" do
    folder = FolderQuery.new.owned_by(current_user).find(folder_id)
    html EditPage, operation: SaveFolder.new(folder), folder: folder
  end
end
