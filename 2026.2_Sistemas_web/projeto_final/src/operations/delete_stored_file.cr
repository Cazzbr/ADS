class DeleteStoredFile < StoredFile::DeleteOperation
  after_commit do |deleted|
    File.delete?(deleted.disk_path)
  end
end
