class StoredFile < BaseModel
  table do
    column name : String
    column content_type : String
    column size_bytes : Int64
    column storage_key : String
    belongs_to owner : User
    belongs_to parent : Folder?
  end
end
