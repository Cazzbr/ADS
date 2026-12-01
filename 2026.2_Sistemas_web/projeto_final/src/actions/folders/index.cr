class Folders::Index < BrowserAction
  get "/folders" do
    html operation: SaveFolder.new, folders: FolderQuery.new.root_of(current_user)
  end
end
