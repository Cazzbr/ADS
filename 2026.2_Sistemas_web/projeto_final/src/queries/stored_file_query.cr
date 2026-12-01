class StoredFileQuery < StoredFile::BaseQuery
  def owned_by(user : User)
    owner_id(user.id)
  end

  def self.used_bytes(user : User) : Int64
    new.owned_by(user).size_bytes.select_sum!
  end
end
