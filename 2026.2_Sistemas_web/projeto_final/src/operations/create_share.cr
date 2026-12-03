class CreateShare < Share::SaveOperation
  needs stored_file : StoredFile

  attribute email : String

  before_save do
    stored_file_id.value = stored_file.id
    validate_required email
    if email_exists = email.value
      if attempt_share_user = UserQuery.new.email(email_exists).first?
        if attempt_share_user.id == stored_file.owner_id
          email.add_error("Não é possível compartilhar com você mesmo")
        elsif ShareQuery.new.for_file_and_user(share_file: stored_file, share_user: attempt_share_user).any?
          email.add_error("Já compartilhado com esse usuário")
        else
          shared_with_id.value = attempt_share_user.id
        end
      else
        email.add_error("Usuário não encontrado")
      end
    end
  end
end
