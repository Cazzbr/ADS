class UpdateUserName < User::SaveOperation
  param_key :user
  include UserNameValidations

  permit_columns name
end
