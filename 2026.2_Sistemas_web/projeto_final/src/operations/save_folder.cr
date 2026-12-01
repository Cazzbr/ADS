class SaveFolder < Folder::SaveOperation
  # To save user provided params to the database, you must permit them
  # https://luckyframework.org/guides/database/saving-records#perma-permitting-columns
  #
  permit_columns name
  before_save do
    validate_size_of name, min: 1, max: 100
    validate_format_of name, with: /[\/\\]/, match: false, message: "não pode conter / ou \\"
  end
end
