class UploadStoredFile < StoredFile::SaveOperation
  needs owner : User
  permit_columns folder_id
  file_attribute :upload

  before_save do
    owner_id.value = owner.id
    validate_required upload

    if fid = folder_id.value
      if FolderQuery.new.owned_by(owner).id(fid).first?.nil?
        folder_id.add_error("pasta inválida")
      end
    end

    if file = upload.value
      size = file.tempfile.size

      name.value = File.basename(file.filename)
      content_type.value = MIME.from_filename?(file.filename) || "application/octet-stream"
      size_bytes.value = size
      storage_key.value = UUID.random.to_s

      validate_size_of name, max: 255
      validate_max_file_size(size)
      validate_quota(size)
    end
  end

  after_save store_on_disk

  private def validate_max_file_size(size : Int64)
    if size > Storage::MAX_FILE_SIZE
      upload.add_error("excede o limite de #{Storage::MAX_FILE_SIZE.humanize_bytes} por arquivo")
    end
  end

  private def validate_quota(size : Int64)
    used = StoredFileQuery.used_bytes(owner)
    if used + size > Storage::MAX_ACCOUNT_SIZE
      upload.add_error("excede o limite da sua conta. você tem #{(Storage::MAX_ACCOUNT_SIZE - used).humanize_bytes} disponíveis")
    end
  end

  private def store_on_disk(stored_file : StoredFile)
    file = upload.value.not_nil!
    Dir.mkdir_p(Storage::UPLOAD_DIR)
    File.copy(file.tempfile.path, stored_file.disk_path)
  end
end
