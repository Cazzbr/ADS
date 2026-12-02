module FolderListing
  private def render_listing(
    folder : Folder?,
    operation : CreateFolder = CreateFolder.new(owner: current_user, parent_id: folder.try(&.id)),
    upload_operation : UploadStoredFile = UploadStoredFile.new(owner: current_user, folder_id: folder.try(&.id)),
  )
    html Folders::IndexPage,
      current_folder: folder,
      operation: operation,
      folders: FolderQuery.new.children_of(current_user, folder),
      files: StoredFileQuery.new.children_of(current_user, folder),
      upload_operation: upload_operation
  end

  private def redirect_to_folder(folder_id : Int64?)
    # se tiver id → Show.with(id), senão → Index
    if id = folder_id
      Folders::Show.with(id)
    else
      Folders::Index
    end
  end

  private def find_folder(folder_id : Int64?) : Folder?
    # nil → nil; id → busca com owned_by(current_user)
    if id = folder_id
    FolderQuery.new.owned_by(current_user).id(folder_id).first?
    end
  end


end
