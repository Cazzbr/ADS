class SaveStoredFile < StoredFile::SaveOperation
  # To save user provided params to the database, you must permit them
  # https://luckyframework.org/guides/database/saving-records#perma-permitting-columns
  #
  # permit_columns name, content_type, size_bytes, storage_key
end
