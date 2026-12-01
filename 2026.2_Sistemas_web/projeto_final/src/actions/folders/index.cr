class Folders::Index < BrowserAction
  get "/folders" do
    html Folders::IndexPage, operation: SaveFolder.new, folders: FolderQuery.new.root_of(current_user), files: StoredFileQuery.new.root_of(current_user), upload_operation: UploadStoredFile.new(owner: current_user)
  end
end
