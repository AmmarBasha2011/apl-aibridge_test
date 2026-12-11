"""مولّد تلقائياً — مكتبة aibridge_test لـ APL.

مكتبة AIBridge للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية AIBridge، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIBRIDGE_TEST_FUNCS = {
    "AI_بريدج_اوتبوت_فاليداتيون_اكتيف_فاليداتور_اكتيف_فاليداتور": "AIBridge.output_validation.active_validator.ActiveValidator",
    "AI_بريدج_اوتبوت_فاليداتيون_اكتيف_فاليداتور_اكتيف_فاليداتور_جلب_اكتيف_فاليداتور": "AIBridge.output_validation.active_validator.ActiveValidator.get_active_validator",
    "AI_بريدج_اوتبوت_فاليداتيون_فاليداتيونس_CSV_ستشيما": "AIBridge.output_validation.validations.CSVSchema",
    "AI_بريدج_اوتبوت_فاليداتيون_فاليداتيونس_CSV_ستشيما_فاليدات": "AIBridge.output_validation.validations.CSVSchema.validate",
    "AI_بريدج_اوتبوت_فاليداتيون_فاليداتيونس_SQL_ستشيما": "AIBridge.output_validation.validations.SQLSchema",
    "AI_بريدج_اوتبوت_فاليداتيون_فاليداتيونس_SQL_ستشيما_فاليدات": "AIBridge.output_validation.validations.SQLSchema.validate",
    "AI_بريدج_اوتبوت_فاليداتيون_فاليداتيونس_XML_ستشيما": "AIBridge.output_validation.validations.XMLSchema",
    "AI_بريدج_اوتبوت_فاليداتيون_فاليداتيونس_XML_ستشيما_فاليدات": "AIBridge.output_validation.validations.XMLSchema.validate",
    "AI_بريدج_اوتبوت_فاليداتيون_فاليداتيونس_جسون_ستشيما": "AIBridge.output_validation.validations.JsonSchema",
    "AI_بريدج_اوتبوت_فاليداتيون_فاليداتيونس_جسون_ستشيما_فاليدات": "AIBridge.output_validation.validations.JsonSchema.validate",
    "AI_بريدج_اوتبوت_فاليداتيون_فاليداتيونس_فاليداتيون": "AIBridge.output_validation.validations.Validation",
    "AI_بريدج_اوتبوت_فاليداتيون_فاليداتيونس_فاليداتيون_فاليدات": "AIBridge.output_validation.validations.Validation.validate",
    "AI_بريدج_برومبتس_برومبت_كومبليتيون_كومبليتيون": "AIBridge.prompts.prompt_completion.Completion",
    "AI_بريدج_برومبتس_برومبت_كومبليتيون_كومبليتيون_إنشاء_برومبت": "AIBridge.prompts.prompt_completion.Completion.create_prompt",
    "AI_بريدج_برومبتس_برومبت_كومبليتيون_كومبليتيون_إنشاء_برومبت_فروم_يد": "AIBridge.prompts.prompt_completion.Completion.create_prompt_from_id",
    "AI_بريدج_برومبتس_برومبت_كومبليتيون_كومبليتيون_بارسير": "AIBridge.prompts.prompt_completion.Completion.parser",
    "AI_بريدج_برومبتس_برومبتس_ساف_برومبت_ينسيرتيون": "AIBridge.prompts.prompts_save.PromptInsertion",
    "AI_بريدج_برومبتس_برومبتس_ساف_برومبت_ينسيرتيون_جلب_برومبت": "AIBridge.prompts.prompts_save.PromptInsertion.get_prompt",
    "AI_بريدج_برومبتس_برومبتس_ساف_برومبت_ينسيرتيون_جلب_كل_برومبت": "AIBridge.prompts.prompts_save.PromptInsertion.get_all_prompt",
    "AI_بريدج_برومبتس_برومبتس_ساف_برومبت_ينسيرتيون_جلب_وقت": "AIBridge.prompts.prompts_save.PromptInsertion.get_time",
    "AI_بريدج_برومبتس_برومبتس_ساف_برومبت_ينسيرتيون_حدّث_برومبت": "AIBridge.prompts.prompts_save.PromptInsertion.update_prompt",
    "AI_بريدج_برومبتس_برومبتس_ساف_برومبت_ينسيرتيون_ساف_برومبت": "AIBridge.prompts.prompts_save.PromptInsertion.save_prompt",
    "AI_بريدج_برومبتس_برومبتس_ساف_برومبت_ينسيرتيون_فاليدات_برومبت": "AIBridge.prompts.prompts_save.PromptInsertion.validate_prompt",
    "AI_بريدج_برومبتس_برومبتس_ساف_برومبت_ينسيرتيون_فاليدات_فاريابليس": "AIBridge.prompts.prompts_save.PromptInsertion.validate_variables",
    "AI_بريدج_برومبتس_برومبتس_فاريباليس_فاريابل_ينسيرتيون": "AIBridge.prompts.prompts_varibales.VariableInsertion",
    "AI_بريدج_برومبتس_برومبتس_فاريباليس_فاريابل_ينسيرتيون_جلب_فاريابل": "AIBridge.prompts.prompts_varibales.VariableInsertion.get_variable",
    "AI_بريدج_برومبتس_برومبتس_فاريباليس_فاريابل_ينسيرتيون_جلب_كل_فاريابل": "AIBridge.prompts.prompts_varibales.VariableInsertion.get_all_variable",
    "AI_بريدج_برومبتس_برومبتس_فاريباليس_فاريابل_ينسيرتيون_جلب_وقت": "AIBridge.prompts.prompts_varibales.VariableInsertion.get_time",
    "AI_بريدج_برومبتس_برومبتس_فاريباليس_فاريابل_ينسيرتيون_حدّث_فاريابليس": "AIBridge.prompts.prompts_varibales.VariableInsertion.update_variables",
    "AI_بريدج_برومبتس_برومبتس_فاريباليس_فاريابل_ينسيرتيون_ساف_فاريابليس": "AIBridge.prompts.prompts_varibales.VariableInsertion.save_variables",
    "AI_بريدج_برومبتس_برومبتس_فاريباليس_فاريابل_ينسيرتيون_فاليداتيس_فاريابليس": "AIBridge.prompts.prompts_varibales.VariableInsertion.validates_variables",
    "AI_بريدج_داتاباس_تابل_وبراتيونس_إنشاء_تابل": "AIBridge.database.table_oprations.create_table",
    "AI_بريدج_داتاباس_تابل_وبراتيونس_تشيك_تابل_يكسيست": "AIBridge.database.table_oprations.check_table_exist",
    "AI_بريدج_داتاباس_دب_لير_DB_لير": "AIBridge.database.db_layer.DBLayer",
    "AI_بريدج_داتاباس_دب_لير_DB_لير_احذف": "AIBridge.database.db_layer.DBLayer.delete",
    "AI_بريدج_داتاباس_دب_لير_DB_لير_تشيك_تابل": "AIBridge.database.db_layer.DBLayer.check_table",
    "AI_بريدج_داتاباس_دب_لير_DB_لير_جلب_حسب_يد": "AIBridge.database.db_layer.DBLayer.get_by_id",
    "AI_بريدج_داتاباس_دب_لير_DB_لير_جلب_كل": "AIBridge.database.db_layer.DBLayer.get_all",
    "AI_بريدج_داتاباس_دب_لير_DB_لير_حدّث": "AIBridge.database.db_layer.DBLayer.update",
    "AI_بريدج_داتاباس_دب_لير_DB_لير_ساف": "AIBridge.database.db_layer.DBLayer.save",
    "AI_بريدج_داتاباس_دب_لير_DB_لير_صفّي_تابل": "AIBridge.database.db_layer.DBLayer.filter_table",
    "AI_بريدج_داتاباس_سقل_سيرفيك_SQL": "AIBridge.database.sql_service.SQL",
    "AI_بريدج_داتاباس_سقل_سيرفيك_SQL_احذف": "AIBridge.database.sql_service.SQL.delete",
    "AI_بريدج_داتاباس_سقل_سيرفيك_SQL_بروسيس": "AIBridge.database.sql_service.SQLProcess",
    "AI_بريدج_داتاباس_سقل_سيرفيك_SQL_بروسيس_احذف": "AIBridge.database.sql_service.SQLProcess.delete",
    "AI_بريدج_داتاباس_سقل_سيرفيك_SQL_بروسيس_تشيك_تابل": "AIBridge.database.sql_service.SQLProcess.check_table",
    "AI_بريدج_داتاباس_سقل_سيرفيك_SQL_بروسيس_جلب_حسب_يد": "AIBridge.database.sql_service.SQLProcess.get_by_id",
    "AI_بريدج_داتاباس_سقل_سيرفيك_SQL_بروسيس_جلب_كل": "AIBridge.database.sql_service.SQLProcess.get_all",
    "AI_بريدج_داتاباس_سقل_سيرفيك_SQL_بروسيس_حدّث": "AIBridge.database.sql_service.SQLProcess.update",
    "AI_بريدج_داتاباس_سقل_سيرفيك_SQL_بروسيس_ساف": "AIBridge.database.sql_service.SQLProcess.save",
    "AI_بريدج_داتاباس_سقل_سيرفيك_SQL_بروسيس_صفّي_تابل": "AIBridge.database.sql_service.SQLProcess.filter_table",
    "AI_بريدج_داتاباس_سقل_سيرفيك_SQL_تشيك_تابل": "AIBridge.database.sql_service.SQL.check_table",
    "AI_بريدج_داتاباس_سقل_سيرفيك_SQL_جلب_حسب_يد": "AIBridge.database.sql_service.SQL.get_by_id",
    "AI_بريدج_داتاباس_سقل_سيرفيك_SQL_جلب_كل": "AIBridge.database.sql_service.SQL.get_all",
    "AI_بريدج_داتاباس_سقل_سيرفيك_SQL_حدّث": "AIBridge.database.sql_service.SQL.update",
    "AI_بريدج_داتاباس_سقل_سيرفيك_SQL_رو_إلى_جسون": "AIBridge.database.sql_service.SQL.row_to_json",
    "AI_بريدج_داتاباس_سقل_سيرفيك_SQL_ساف": "AIBridge.database.sql_service.SQL.save",
    "AI_بريدج_داتاباس_سقل_سيرفيك_SQL_صفّي_تابل": "AIBridge.database.sql_service.SQL.filter_table",
    "AI_بريدج_داتاباس_سيسيون_جلب_وري": "AIBridge.database.session.get_uri",
    "AI_بريدج_داتاباس_سيسيون_دب_سيسيون": "AIBridge.database.session.db_session",
    "AI_بريدج_داتاباس_موديلس_برومبتس_برومبتس": "AIBridge.database.models.prompts.Prompts",
    "AI_بريدج_داتاباس_موديلس_فاريابليس_فاريابليس": "AIBridge.database.models.variables.Variables",
    "AI_بريدج_داتاباس_موديلس_ي_ريسبونس_AI_ريسبونس": "AIBridge.database.models.ai_response.AIResponse",
    "AI_بريدج_داتاباس_نو_سقل_سيرفيك_مونجو_سيسيون": "AIBridge.database.no_sql_service.mongo_session",
    "AI_بريدج_داتاباس_نو_سقل_سيرفيك_مونجودب": "AIBridge.database.no_sql_service.Mongodb",
    "AI_بريدج_داتاباس_نو_سقل_سيرفيك_مونجودب_احذف": "AIBridge.database.no_sql_service.Mongodb.delete",
    "AI_بريدج_داتاباس_نو_سقل_سيرفيك_مونجودب_تشيك_تابل": "AIBridge.database.no_sql_service.Mongodb.check_table",
    "AI_بريدج_داتاباس_نو_سقل_سيرفيك_مونجودب_جلب_حسب_يد": "AIBridge.database.no_sql_service.Mongodb.get_by_id",
    "AI_بريدج_داتاباس_نو_سقل_سيرفيك_مونجودب_جلب_كل": "AIBridge.database.no_sql_service.Mongodb.get_all",
    "AI_بريدج_داتاباس_نو_سقل_سيرفيك_مونجودب_حدّث": "AIBridge.database.no_sql_service.Mongodb.update",
    "AI_بريدج_داتاباس_نو_سقل_سيرفيك_مونجودب_ساف": "AIBridge.database.no_sql_service.Mongodb.save",
    "AI_بريدج_داتاباس_نو_سقل_سيرفيك_مونجودب_صفّي_تابل": "AIBridge.database.no_sql_service.Mongodb.filter_table",
    "AI_بريدج_سيتكونفيج_جلب_إعداد_مسار": "AIBridge.setconfig.get_config_path",
    "AI_بريدج_سيتكونفيج_ضبط_إعداد": "AIBridge.setconfig.SetConfig",
    "AI_بريدج_سيتكونفيج_ضبط_إعداد_اقرأ_يامل": "AIBridge.setconfig.SetConfig.read_yaml",
    "AI_بريدج_سيتكونفيج_ضبط_إعداد_اكتب_يامل": "AIBridge.setconfig.SetConfig.write_yaml",
    "AI_بريدج_سيتكونفيج_ضبط_إعداد_ريديس_إعداد": "AIBridge.setconfig.SetConfig.redis_config",
    "AI_بريدج_سيتكونفيج_ضبط_إعداد_ضبط_ابي_مفتاح": "AIBridge.setconfig.SetConfig.set_api_key",
    "AI_بريدج_سيتكونفيج_ضبط_إعداد_ضبط_دب_كونفونفيج": "AIBridge.setconfig.SetConfig.set_db_confonfig",
    "AI_بريدج_كونستانت_كومون_بارس_ابي_مفتاح": "AIBridge.constant.common.parse_api_key",
    "AI_بريدج_كونستانت_كومون_بارس_فرومات": "AIBridge.constant.common.parse_fromat",
    "AI_بريدج_كونستانت_كومون_جلب_داتاباس_وبج": "AIBridge.constant.common.get_database_obj",
    "AI_بريدج_كونستانت_كومون_جلب_نو_سقل_وبج": "AIBridge.constant.common.get_no_sql_obj",
    "AI_بريدج_كويوي_ينتيجراتيون_اسيجن_كويوي_اسيجن": "AIBridge.queue_integration.assign_queue.Assign",
    "AI_بريدج_كويوي_ينتيجراتيون_اسيجن_كويوي_اسيجن_جلب_كويوي": "AIBridge.queue_integration.assign_queue.Assign.get_queue",
    "AI_بريدج_كويوي_ينتيجراتيون_كويوي_موديل_ريديس_MQ": "AIBridge.queue_integration.queue_model.ReddisMQ",
    "AI_بريدج_كويوي_ينتيجراتيون_كويوي_موديل_ريديس_MQ_باكجراوند_بروسيس": "AIBridge.queue_integration.queue_model.ReddisMQ.background_process",
    "AI_بريدج_كويوي_ينتيجراتيون_كويوي_موديل_ريديس_MQ_ديكويوي": "AIBridge.queue_integration.queue_model.ReddisMQ.dequeue",
    "AI_بريدج_كويوي_ينتيجراتيون_كويوي_موديل_ريديس_MQ_لوكال_باكجوروند_بروسيس": "AIBridge.queue_integration.queue_model.ReddisMQ.local_backgorund_process",
    "AI_بريدج_كويوي_ينتيجراتيون_كويوي_موديل_ريديس_MQ_ينكويوي": "AIBridge.queue_integration.queue_model.ReddisMQ.enqueue",
    "AI_بريدج_كويوي_ينتيجراتيون_كويوي_موديل_كويوي_سيرفيك": "AIBridge.queue_integration.queue_model.QueueService",
    "AI_بريدج_كويوي_ينتيجراتيون_كويوي_موديل_كويوي_سيرفيك_باكجراوند_بروسيس": "AIBridge.queue_integration.queue_model.QueueService.background_process",
    "AI_بريدج_كويوي_ينتيجراتيون_كويوي_موديل_كويوي_سيرفيك_ديكويوي": "AIBridge.queue_integration.queue_model.QueueService.dequeue",
    "AI_بريدج_كويوي_ينتيجراتيون_كويوي_موديل_كويوي_سيرفيك_لوكال_باكجوروند_بروسيس": "AIBridge.queue_integration.queue_model.QueueService.local_backgorund_process",
    "AI_بريدج_كويوي_ينتيجراتيون_كويوي_موديل_كويوي_سيرفيك_ينكويوي": "AIBridge.queue_integration.queue_model.QueueService.enqueue",
    "AI_بريدج_كويوي_ينتيجراتيون_ميساج_كويوي_ميساج_Q": "AIBridge.queue_integration.message_queue.MessageQ",
    "AI_بريدج_كويوي_ينتيجراتيون_ميساج_كويوي_ميساج_Q_لوكال_بروسيس": "AIBridge.queue_integration.message_queue.MessageQ.local_process",
    "AI_بريدج_كويوي_ينتيجراتيون_ميساج_كويوي_ميساج_Q_مق_ديكوي": "AIBridge.queue_integration.message_queue.MessageQ.mq_deque",
    "AI_بريدج_كويوي_ينتيجراتيون_ميساج_كويوي_ميساج_Q_مق_ينكوي": "AIBridge.queue_integration.message_queue.MessageQ.mq_enque",
    "AI_بريدج_ي_سيرفيسيس_بروسيس_مق_بروسيس_MQ": "AIBridge.ai_services.process_mq.ProcessMQ",
    "AI_بريدج_ي_سيرفيسيس_بروسيس_مق_بروسيس_MQ_جلب_بروسيس_مق": "AIBridge.ai_services.process_mq.ProcessMQ.get_process_mq",
    "AI_بريدج_ي_سيرفيسيس_وبيني_سيرفيسيس_افتح_AI_سيرفيك": "AIBridge.ai_services.openai_services.OpenAIService",
    "AI_بريدج_ي_سيرفيسيس_وبيني_سيرفيسيس_افتح_AI_سيرفيك_جلب_ريسبونس": "AIBridge.ai_services.openai_services.OpenAIService.get_response",
    "AI_بريدج_ي_سيرفيسيس_وبيني_سيرفيسيس_افتح_AI_سيرفيك_جينيرات": "AIBridge.ai_services.openai_services.OpenAIService.generate",
    "AI_بريدج_ي_سيرفيسيس_ي_ابستراكتيون_AI_ينتيرفاك": "AIBridge.ai_services.ai_abstraction.AIInterface",
    "AI_بريدج_ي_سيرفيسيس_ي_ابستراكتيون_AI_ينتيرفاك_جلب_ريسبونس": "AIBridge.ai_services.ai_abstraction.AIInterface.get_response",
    "AI_بريدج_ي_سيرفيسيس_ي_ابستراكتيون_AI_ينتيرفاك_جينيرات": "AIBridge.ai_services.ai_abstraction.AIInterface.generate",
    "AI_بريدج_ي_سيرفيسيس_ي_سيرفيسيس_ريسبونس_فيتش_AI_ريسبونس": "AIBridge.ai_services.ai_services_response.FetchAIResponse",
    "AI_بريدج_ي_سيرفيسيس_ي_سيرفيسيس_ريسبونس_فيتش_AI_ريسبونس_جلب_ريسبونس": "AIBridge.ai_services.ai_services_response.FetchAIResponse.get_response",
    "AI_بريدج_ي_سيرفيسيس_ي_سيرفيسيس_ريسبونس_فيتش_AI_ريسبونس_جلب_وقت": "AIBridge.ai_services.ai_services_response.FetchAIResponse.get_time",
    "AI_بريدج_ي_سيرفيسيس_ي_سيرفيسيس_ريسبونس_فيتش_AI_ريسبونس_ساف_ريسبونس": "AIBridge.ai_services.ai_services_response.FetchAIResponse.save_response",
    "AI_بريدج_يكسيبتيونس_AI_بريدج_استثناء": "AIBridge.exceptions.AIBridgeException",
    "AI_بريدج_يكسيبتيونس_AI_ريسبونس_استثناء": "AIBridge.exceptions.AIResponseException",
    "AI_بريدج_يكسيبتيونس_إعداد_استثناء": "AIBridge.exceptions.ConfigException",
    "AI_بريدج_يكسيبتيونس_اسيجن_كويوي_استثناء": "AIBridge.exceptions.AssignQueueException",
    "AI_بريدج_يكسيبتيونس_افتح_AI_استثناء": "AIBridge.exceptions.OpenAIException",
    "AI_بريدج_يكسيبتيونس_بروسيس_MQ_استثناء": "AIBridge.exceptions.ProcessMQException",
    "AI_بريدج_يكسيبتيونس_برومبت_ساف_استثناء": "AIBridge.exceptions.PromptSaveException",
    "AI_بريدج_يكسيبتيونس_برومبت_كومبليتيون_استثناء": "AIBridge.exceptions.PromptCompletionException",
    "AI_بريدج_يكسيبتيونس_داتاباس_استثناء": "AIBridge.exceptions.DatabaseException",
    "AI_بريدج_يكسيبتيونس_فاريباليس_استثناء": "AIBridge.exceptions.VaribalesException",
    "AI_بريدج_يكسيبتيونس_فاليداتيون_استثناء": "AIBridge.exceptions.ValidationException",
    "AI_بريدج_يكسيبتيونس_ميساج_كويوي_استثناء": "AIBridge.exceptions.MessageQueueException",
}

AIBRIDGE_TEST_CONSTS = {
    "AI_بريدج_سيتكونفيج_LINUX_MACOS_PATH": "AIBridge.setconfig.LINUX_MACOS_PATH",
    "AI_بريدج_سيتكونفيج_كوستوم_إعداد_PATH": "AIBridge.setconfig.CUSTOM_CONFIG_PATH",
    "AI_بريدج_كونستانت_كونستانت_LINUX_MACOS_PATH": "AIBridge.constant.constant.LINUX_MACOS_PATH",
    "AI_بريدج_كونستانت_كونستانت_كوستوم_إعداد_PATH": "AIBridge.constant.constant.CUSTOM_CONFIG_PATH",
}

IMPORT_MODULES = ['AIBridge', 'AIBridge.ai_services.ai_abstraction', 'AIBridge.ai_services.ai_services_response', 'AIBridge.ai_services.openai_services', 'AIBridge.ai_services.process_mq', 'AIBridge.constant.common', 'AIBridge.constant.constant', 'AIBridge.database.db_layer', 'AIBridge.database.models.ai_response', 'AIBridge.database.models.prompts', 'AIBridge.database.models.variables', 'AIBridge.database.no_sql_service', 'AIBridge.database.session', 'AIBridge.database.sql_service', 'AIBridge.database.table_oprations', 'AIBridge.exceptions', 'AIBridge.output_validation.active_validator', 'AIBridge.output_validation.validations', 'AIBridge.prompts.prompt_completion', 'AIBridge.prompts.prompts_save', 'AIBridge.prompts.prompts_varibales', 'AIBridge.queue_integration.assign_queue', 'AIBridge.queue_integration.message_queue', 'AIBridge.queue_integration.queue_model', 'AIBridge.setconfig']
IMPORT_CHECK = r"(?<![\w.])(?:AIBridge)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIBRIDGE_TEST_HELP = [
    "# aibridge_test - مكتبة AIBridge للغة APL",
]

_AIBRIDGE_TEST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aibridge_test_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIBRIDGE_TEST_CONSTS:
        return AIBRIDGE_TEST_CONSTS[word]
    if word in AIBRIDGE_TEST_FUNCS:
        return AIBRIDGE_TEST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIBRIDGE_TEST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIBRIDGE_TEST_TOKEN.sub(_aibridge_test_replace, text)
