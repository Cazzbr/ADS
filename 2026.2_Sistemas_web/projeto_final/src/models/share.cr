class Share < BaseModel
  table do
    belongs_to stored_file : StoredFile
    belongs_to shared_with : User
  end
end
