class FolderQuery < Folder::BaseQuery
  def owned_by(user : User)
    owner_id(user.id)
  end

  def at_root
    parent_id.is_nil
  end

  def children_of(user : User, folder : Folder?)
    scoped = folder ? owned_by(user).parent_id(folder.id) : owned_by(user).at_root
    scoped.name.asc_order
  end
end
