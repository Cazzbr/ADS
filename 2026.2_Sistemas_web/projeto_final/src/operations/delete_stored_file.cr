class DeleteStoredFile < StoredFile::DeleteOperation
  after_delete do |deleted|
    File.delete?(deleted.disk_path)
  end

end
