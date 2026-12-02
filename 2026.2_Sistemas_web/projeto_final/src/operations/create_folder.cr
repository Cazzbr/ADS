class CreateFolder < Folder::SaveOperation
  include FolderNameValidations

  needs owner : User
  permit_columns name, parent_id

  before_save do
    owner_id.value = owner.id
    if pid = parent_id.value
      if FolderQuery.new.owned_by(owner).id(pid).first?.nil?
        parent_id.add_error("pasta inválida")
      end
    end
  end
end
