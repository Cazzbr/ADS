class AddNameToUsers::V20261128234453 < Avram::Migrator::Migration::V1
  def migrate
    alter table_for(User) do
      add name : String, fill_existing_with: "Sem nome"
    end
  end

  def rollback
    alter table_for(User) do
      remove :name
    end
  end
end
