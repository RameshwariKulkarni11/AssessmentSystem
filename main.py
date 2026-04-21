from config_loader import AssessmentConfig

def calculate_evaluation(tech_raw, behav_raw, cfg):
    """
    Calculates the final weighted score based on the config rules.
    Example: (85 * 0.8) + (70 * 0.2)
    """
    tw = cfg.get_setting("scoring_rules", "technical_weight")
    bw = cfg.get_setting("scoring_rules", "behavioral_weight")
    pass_mark = cfg.get_setting("scoring_rules", "passing_score")

    # The Formula
    final_score = (tech_raw * tw) + (behav_raw * bw)
    status = "SELECTED" if final_score >= pass_mark else "REJECTED"
    
    return round(final_score, 2), status

def run_assessment_system():
    print("--- Interview Assessment Management System ---")
    
    # 1. Dynamic Loading
    # You can type 'config.json' or 'science_config.json' etc.
    file_name = input("Enter the configuration file to load (e.g., config.json): ")
    cfg = AssessmentConfig(file_name)

    # 2. Centralized Validation
    # Checks if the file exists and if the scoring logic is correct
    if not cfg.data or not cfg.validate_config():
        print("❌ System failed to initialize. Please check your config file.")
        return

    # 3. Accessing Timing and Question Rules
    role = cfg.get_setting("role_name")
    q_count = cfg.get_setting("question_count")
    duration = cfg.get_setting("timing_rules", "duration_minutes")

    print(f"\n--- Session Details ---")
    print(f"Role: {role}")
    print(f"Questions: {q_count}")
    print(f"Time Limit: {duration} minutes")
    print("-----------------------\n")

    # 4. Simulation of Scoring (Deliverable: Scoring Rules)
    print("Simulating candidate evaluation...")
    t_score = float(input("Enter Technical Score (0-100): "))
    b_score = float(input("Enter Behavioral Score (0-100): "))

    final_score, result = calculate_evaluation(t_score, b_score, cfg)

    print(f"\n--- Final Assessment Report ---")
    print(f"Weighted Total: {final_score}%")
    print(f"Status: {result}")
    print("-------------------------------")

if __name__ == "__main__":
    run_assessment_system()