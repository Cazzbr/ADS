module FolderNameValidations
  macro included
    before_save run_name_validations
  end

  private def run_name_validations
    validate_size_of name, min: 1, max: 100
    validate_format_of name, with: /[\/\\]/, match: false, message: "não pode conter / ou \\"
  end
end
