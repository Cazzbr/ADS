class CreateStoredFiles::V20261201003415 < Avram::Migrator::Migration::V1
  def migrate
    # Learn about migrations at: https://luckyframework.org/guides/database/migrations
    create table_for(StoredFile) do
      primary_key id : Int64
      add_timestamps
      add name : String
      add content_type : String
      add size_bytes : Int64
      add storage_key : String, unique: true
      add_belongs_to owner : User, on_delete: :cascade
      add_belongs_to folder : Folder?, on_delete: :cascade
    end
  end

  def rollback
    drop table_for(StoredFile)
  end
end
