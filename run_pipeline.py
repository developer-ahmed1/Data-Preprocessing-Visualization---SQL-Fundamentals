import data_cleaning
import data_visualization
import feature_engineering
import database_operations

def main():
    print("=========================================")
    raw_file = data_cleaning.download_dataset()
    cleaned_df = data_cleaning.clean_data(raw_file)
    
    data_visualization.generate_plots("titanic_cleaned.csv")
    
    feature_engineering.engineer_features("titanic_cleaned.csv")
    
    database_operations.setup_database("titanic_cleaned.csv", "titanic.db")
    
    # Try loading report_generator to keep local docx generation functional
    # without failing in Git clones where report_generator is excluded
    try:
        import report_generator
        report_generator.generate_report("titanic.db")
    except ImportError:
        print("\nNote: report_generator.py not found. Skipping Word report generation.")
        
    print("=========================================")
    print("Pipeline Execution Complete!")

if __name__ == "__main__":
    main()
