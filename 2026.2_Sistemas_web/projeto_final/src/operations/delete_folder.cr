class DeleteFolder < Folder::DeleteOperation
  @disk_paths = [] of String

  before_delete do
    ids = folder_tree_ids(record.id)
    @disk_paths = StoredFileQuery.new.folder_id.in(ids).map(&.disk_path)
  end

  after_commit do |_|
    @disk_paths.each do |stored_file_path|
      File.delete?(stored_file_path)
    end
  end

  private def folder_tree_ids(root_id : Int64) : Array(Int64)
    all = [root_id]
    level = [root_id]
    until level.empty?
      level = FolderQuery.new.parent_id.in(level).map(&.id)
      all.concat(level)
    end
    all
  end
end
