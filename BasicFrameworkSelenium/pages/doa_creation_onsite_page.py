from selenium.webdriver.common.by import By
from utils.helpers import Helper

class OnsitePage(Helper):

    btn_online = ((By.XPATH, "//div[@title='Online']"), "Online button")
    btn_press_onsite = ((By.XPATH, "//div[@aria-label='Onsite']"), "Press Onsite")
    btn_choose_form = ((By.XPATH, "//div[@title='Empty form']"), "Empty form button")
    btn_Doa_title = ((By.ID, "name"), "Title field")
    btn_assigment_country_dropdown = ((By.XPATH, "//*[@id='country']//span[contains(@class, 'p-dropdown-trigger-icon')]"), "Country dropdown")
    btn_assigment_country = ((By.XPATH, "//li[@aria-label='Armenia']"), "Country Armenia")
    btn_volunteer_category_dropdown = ((By.XPATH,"//*[@id='volunteersCategory']/*/span"), "Volunteer Category dropdown")
    btn_volunteer_category = ((By.XPATH,"//li[contains(@class,'p-dropdown-item') and @aria-label='Refugee UN Volunteer']"), "Volunteer Category")
    btn_number_of_assignments = ((By.XPATH, "//*[@id='volunteersNumber']/input"), "Number of assignments")
    btn_start_date_calendar = ((By.XPATH, "//*[@id='startDate']/input"), "Start date calendar")
    btn_start_date = ((By.XPATH, "(//td[@class='']//span[text()='30'])[1]"), "Start date")
    btn_duration_in_months = ((By.XPATH, "//*[@id='duration']/input"), "Duration in months")
    btn_sustainable_dev_goal_dropdown = ((By.XPATH, "//*[@id='sdgType']//span[contains(@class, 'p-dropdown-trigger-icon')]"), "SDG dropdown")
    btn_sustainable_dev_goal = ((By.XPATH, "//li[@aria-label='14. Life below water']"), "SDG Life below water")
    btn_assignment_context = ((By.ID, "context"), "Assignment context")
    btn_task_description = ((By.ID, "taskDescription"), "Task description")
    btn_areas_of_educational_specialization = ((By.ID,"specializationArea"), "Areas of Educational Specialization")
    btn_relevant_experience_required = ((By.XPATH,"//*[@id='requiredExperience']/input"),"Relevant experience required")
    btn_required_skills_and_experience = ((By.XPATH,"//*[@id='requiredSkillExperience']"),"Required skills and experience")
    btn_area_of_expertise_dropdown = ((By.XPATH,"//*[@id='expertiseAreas']//div[contains(@class,'p-multiselect-trigger')]//span[contains(@class,'pi-chevron-down')]"),"Area of expertise")
    btn_area_of_expertise_choose = ((By.XPATH, "//li[contains(@class,'p-multiselect-item')]//label[normalize-space(text())='Architecture and settlements']/preceding-sibling::div"), "Area of expertise choosing")
    btn_required_education_dropdown = ((By.XPATH,"//div[@id='requiredEducation']//div[contains(@class,'p-dropdown-trigger')]//span[contains(@class,'pi-chevron-down')]"),"Required_education /dropdown/")
    btn_required_education = ((By.XPATH,"//li[@role='option' and normalize-space(text())='Doctoral degree']"),"Required_education")
    btn_add_language = ((By.XPATH, "//button[@aria-label='Add language']"), "Add language button")
    btn_language_dropdown = ((By.XPATH, "//*[@id='language']//span[contains(@class, 'p-dropdown-trigger-icon')]"), "Language dropdown")
    btn_language = ((By.XPATH, "//li[@aria-label='Armenian W']"), "Language Armenian W")
    btn_language_proficiency_dropdown = ((By.XPATH, "//*[@id='level']//span[contains(@class, 'p-dropdown-trigger-icon')]"), "Language level dropdown")
    btn_language_proficiency = ((By.XPATH, "//li[@aria-label='Basic']"), "Language level Basic")
    btn_sub_add_language = ((By.XPATH, "//button[@data-testid='submitButtonId']"), "Submit language button")
    btn_competencies_and_values = ((By.ID,"competency"), "Competencies and values")
    btn_living_conditions = ((By.ID, "livingConditions"), "Living conditions and other remarks")
    btn_onsite_assignments_new = ((By.XPATH,"//*[@id='DoaCreationFormComponent__DoaCreationForm']//button//span[text()='New']"), "Onsite assignments New")
    btn_duty_station_dropdown = ((By.XPATH, "//*[@id='dutyStation']//div[contains(@class,'p-dropdown-trigger')]//span[contains(@class,'pi-chevron-down')]"), "Duty station")
    btn_duty_station_choose = ((By.XPATH, "//li[@role='option' and normalize-space(text())='Goris']"), "Duty station choose")
    btn_UN_volunteer_reports = ((By.ID, "volunteerReports"), "UN Volunteer reports to")
    btn_hiring_manager_dropdown = ((By.XPATH, "//*[@id='hiringManagerUser']//div[contains(@class,'p-dropdown-trigger')]//span[contains(@class,'pi-chevron-down')]"), "Hiring manager for this assignment /dropdown/")
    btn_hiring_manager = ((By.XPATH, "//li[@role='option' and normalize-space(text())='HOST ENTITY - host_entity_25@yopmail.com']"), "Hiring manager for this assignment")
    btn_supervisor_dropdown = ((By.XPATH, "//*[@id='supervisorUser']//div[contains(@class,'p-dropdown-trigger')]//span[contains(@class,'pi-chevron-down')]"), "Supervisor /dropdown/")
    btn_supervisor = ((By.XPATH, "(//div[contains(@class,'p-dropdown-panel')]//ul/li[contains(@class,'p-dropdown-item') and @aria-label='HOST ENTITY - host_entity_25@yopmail.com'])[2]"),"Supervisor")
    btn_add_assignment = ((By.XPATH, "//button[.//span[text()='Add assignment']]//span"), "Add assignment")
    btn_continue = ((By.XPATH, "//div[contains(@class,'form__bar__item__btn-container')]//button[text()='Continue']"), "Continue")
    btn_submit_to_UNV = ((By.XPATH, "//div[contains(@class,'p-grid') and contains(@class,'p-dir-rev')]//button[text()='Submit to UNV']"),"Submit to UNV")
    btn_fully_funded = ((By.XPATH,"//*[@id='isFullyFunding']//div[contains(@class,'p-selectbutton')]//div[@aria-label='Fully funded']"), "Fully Funded")
    btn_checkbox = ((By.XPATH,"//*[@id='DoaFundingForm']//input[@type='checkbox' and @aria-label='isGenericPoolSelection-label']"),"Checkbox")
    btn_submit_to_UNV = ((By.XPATH,"//div[contains(@class,'p-grid') and contains(@class,'p-dir-rev')]//button[@aria-label='Submit to UNV']"),"Submit to UNV")
    btn_complete = ((By.CSS_SELECTOR, "button.btn.btn-special.btn--lt"), "Complete button")


    def fill_onsite(self, num):

        txt = Helper.generate_random_text()

        btn_press_onsite = self.find_element(self.btn_press_onsite)
        onsite_pressed = btn_press_onsite.get_attribute("aria-pressed")
        if onsite_pressed != "true":
            btn_press_onsite()

        self.find_element_and_click(self.btn_choose_form)
        self.find_element_send_keys(self.btn_Doa_title,txt)
        self.find_element_and_click(self.btn_assigment_country_dropdown)
        self.find_element_and_click(self.btn_assigment_country)
        self.find_element_and_click(self.btn_volunteer_category_dropdown)
        self.find_element_and_click(self.btn_volunteer_category)
        self.find_element_and_click(self.btn_volunteer_category)
        self.find_element_send_keys(self.btn_number_of_assignments,num)
        self.find_element_and_click(self.btn_start_date_calendar)
        self.find_element_and_click(self.btn_start_date)
        self.find_element_send_keys(self.btn_duration_in_months,num)
        self.find_element_and_click(self.btn_sustainable_dev_goal_dropdown)
        self.find_element_and_click(self.btn_sustainable_dev_goal)
        self.find_element_send_keys(self.btn_assignment_context,txt)
        self.find_element_send_keys(self.btn_task_description,txt)
        self.find_element_send_keys(self.btn_areas_of_educational_specialization,txt)
        self.find_element_send_keys(self.btn_relevant_experience_required,num)
        self.find_element_send_keys(self.btn_required_skills_and_experience,txt)
        self.find_element_and_click(self.btn_area_of_expertise_dropdown)
        self.find_element_and_click(self.btn_area_of_expertise_choose)
        self.find_element_and_click(self.btn_required_education_dropdown)
        self.find_element_and_click(self.btn_required_education)
        self.find_element_and_click(self.btn_required_education)
        self.find_element_and_click(self.btn_add_language)
        self.find_element_and_click(self.btn_language_dropdown)
        self.find_element_and_click(self.btn_language_dropdown)
        self.find_element_and_click(self.btn_language)
        self.find_element_and_click(self.btn_language_proficiency_dropdown)
        self.find_element_and_click(self.btn_language_proficiency)
        self.find_element_and_click(self.btn_sub_add_language)
        self.find_element_and_click(self.btn_continue)
        self.find_element_send_keys(self.btn_competencies_and_values,txt)
        self.find_element_send_keys(self.btn_living_conditions,txt)
        self.find_element_and_click(self.btn_onsite_assignments_new)
        self.find_element_and_click(self.btn_duty_station_dropdown)
        self.find_element_and_click(self.btn_duty_station_dropdown)
        self.find_element_and_click(self.btn_duty_station_choose)
        self.find_element_send_keys(self.btn_UN_volunteer_reports,txt)
        self.find_element_and_click(self.btn_hiring_manager_dropdown)
        self.find_element_and_click(self.btn_hiring_manager)
        self.find_element_and_click(self.btn_supervisor_dropdown)
        self.find_element_and_click(self.btn_supervisor)
        self.find_element_and_click(self.btn_add_assignment)
        self.find_element_and_click(self.btn_continue)
        self.find_element_and_click(self.btn_fully_funded)
        self.find_element_and_click(self.btn_checkbox)
        self.find_element_and_click(self.btn_submit_to_UNV)
        self.find_element_and_click(self.btn_complete)



































