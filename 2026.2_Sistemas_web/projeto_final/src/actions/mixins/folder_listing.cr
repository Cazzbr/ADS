module FolderListing
  private def render_listing(
    folder : Folder?,
    operation : SaveFolder = SaveFolder.new,
    upload_operation : UploadStoredFile = UploadStoredFile.new(owner: current_user),
  )
    html Folders::IndexPage,
      current_folder: folder,
      operation: operation,
      folders: FolderQuery.new.children_of(current_user, folder),
      files: StoredFileQuery.new.children_of(current_user, folder),
      upload_operation: upload_operation
  end
end
