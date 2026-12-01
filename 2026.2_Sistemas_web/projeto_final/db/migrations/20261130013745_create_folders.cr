class CreateFolders::V20261130013745 < Avram::Migrator::Migration::V1
  def migrate
    # Learn about migrations at: https://luckyframework.org/guides/database/migrations
    create table_for(Folder) do
      primary_key id : Int64
      add_timestamps
      add name : String
      add_belongs_to owner : User, on_delete: :cascade
      add_belongs_to parent : Folder?, on_delete: :cascade
    end
  end

  def rollback
    drop table_for(Folder)
  end
end
