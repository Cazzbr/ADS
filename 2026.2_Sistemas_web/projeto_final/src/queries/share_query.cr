class ShareQuery < Share::BaseQuery
  def for_file_and_user(share_file : StoredFile, share_user : User)
    is_file_shared(share_file).is_shared_with(share_user)
  end

  def is_shared_with(user : User)
    shared_with_id(user.id)
  end

  def is_file_shared(file : StoredFile)
    stored_file_id(file.id)
  end
end
