class SaveFolder < Folder::SaveOperation
  # To save user provided params to the database, you must permit them
  # https://luckyframework.org/guides/database/saving-records#perma-permitting-columns
  #
  include FolderNameValidations

  permit_columns name
end
