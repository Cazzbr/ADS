module UserNameValidations
  macro included
    before_save run_name_validations
  end

  private def run_name_validations
    validate_required name
    validate_size_of name, min: 2, max: 80
  end
end
