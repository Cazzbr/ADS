class Folder < BaseModel
  table do
    column name : String
    belongs_to owner : User
    belongs_to parent : Folder?
  end
end
