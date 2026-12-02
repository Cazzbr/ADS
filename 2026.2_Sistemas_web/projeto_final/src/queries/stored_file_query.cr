class StoredFileQuery < StoredFile::BaseQuery
  def owned_by(user : User)
    owner_id(user.id)
  end

  def self.used_bytes(user : User) : Int64
    new.owned_by(user).size_bytes.select_sum!
  end

  def at_root
    folder_id.is_nil
  end

  def root_of(user : User)
    owned_by(user).at_root.name.asc_order
  end

  # Quem pode VER e BAIXAR. Hoje é só o dono; no passo de compartilhamento, só este método muda.
  def visible_to(user : User)
    owned_by(user)
  end
end
