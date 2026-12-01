class FolderQuery < Folder::BaseQuery
  def owned_by(user : User)
    owner_id(user.id)
  end

  def at_root
    parent_id.is_nil
  end

  def root_of(user : User)
    owned_by(user).at_root.name.asc_order
  end
end
