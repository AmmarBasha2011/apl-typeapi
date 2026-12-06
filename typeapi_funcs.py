"""مولّد تلقائياً — مكتبة typeapi لـ APL.

مكتبة typeapi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية typeapi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TYPEAPI_FUNCS = {
    "تيبيبي_باكبورت_ينسبيكت_جلب_انوتاتيونس": "typeapi.backport.inspect.get_annotations",
    "تيبيبي_تيبيهينت_اتحاد_نوع_هينت": "typeapi.typehint.UnionTypeHint",
    "تيبيبي_تيبيهينت_اتحاد_نوع_هينت_ويثاوت_لاشيء_نوع": "typeapi.typehint.UnionTypeHint.without_none_type",
    "تيبيبي_تيبيهينت_اتحاد_نوع_هينت_يملك_لاشيء_نوع": "typeapi.typehint.UnionTypeHint.has_none_type",
    "تيبيبي_تيبيهينت_انوتاتيد_نوع_هينت": "typeapi.typehint.AnnotatedTypeHint",
    "تيبيبي_تيبيهينت_تيست_تيست_اتحاد_نوع_هينت_لاشيء_نوع": "typeapi.typehint_test.test__UnionTypeHint__none_type",
    "تيبيبي_تيبيهينت_تيست_تيست_كلاس_فار_نوع_هينت_انسخ_ويث_ارجس": "typeapi.typehint_test.test__ClassVarTypeHint__copy_with_args",
    "تيبيبي_تيبيهينت_تيست_تيست_كلاس_نوع_هينت_باراميتريز": "typeapi.typehint_test.test__ClassTypeHint__parametrize",
    "تيبيبي_تيبيهينت_تيست_تيست_كلاس_نوع_هينت_جينيريك_كلاس_هيرارتشي": "typeapi.typehint_test.test__ClassTypeHint__generic_class_hierarchy",
    "تيبيبي_تيبيهينت_تيست_تيست_كلاس_نوع_هينت_ريكورس_باسيس_جينيريك": "typeapi.typehint_test.test__ClassTypeHint__recurse_bases_generic",
    "تيبيبي_تيبيهينت_تيست_تيست_كلاس_نوع_هينت_ريكورس_باسيس_فور_قائمة_سوبكلاس": "typeapi.typehint_test.test__ClassTypeHint__recurse_bases_for_list_subclass",
    "تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_أي": "typeapi.typehint_test.test__TypeHint__any",
    "تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_اتحاد": "typeapi.typehint_test.test__TypeHint__union",
    "تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_انوتاتيد": "typeapi.typehint_test.test__TypeHint__annotated",
    "تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_باراميتيريزيد_أنواع": "typeapi.typehint_test.test__TypeHint__parameterized_types",
    "تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_تو_عناصر": "typeapi.typehint_test.test__TypeHint__two_items",
    "تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_ريبيتيد": "typeapi.typehint_test.test__TypeHint__repeated",
    "تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_سينجل_عنصر": "typeapi.typehint_test.test__TypeHint__single_item",
    "تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_صحيح": "typeapi.typehint_test.test__TypeHint__int",
    "تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_صف_يفالوات": "typeapi.typehint_test.test__TypeHint__tuple_evaluate",
    "تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_فروم_جينيريك_ويث_ونباوند_تيبيفار": "typeapi.typehint_test.test__TypeHint__from_generic_with_unbound_typevar",
    "تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_فروم_فوتور_سينتاكس_فوروارد_ريف_اتحاد": "typeapi.typehint_test.test__TypeHint__from_future_syntax_ForwardRef_union",
    "تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_فروم_فوتور_سينتاكس_فوروارد_ريف_بويلتين_سوبسكريبت": "typeapi.typehint_test.test__TypeHint__from_future_syntax_ForwardRef_builtin_subscript",
    "تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_فروم_فوروارد_ريف_ويث_ليتيرال": "typeapi.typehint_test.test__TypeHint__from_ForwardRef_with_literal",
    "تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_فروم_فوروارد_ريف_ينستانك": "typeapi.typehint_test.test__TypeHint__from_ForwardRef_instance",
    "تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_فروم_نص": "typeapi.typehint_test.test__TypeHint__from_string",
    "تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_فروم_نوع_فار": "typeapi.typehint_test.test__TypeHint__from_TypeVar",
    "تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_فروم_نيوتيب": "typeapi.typehint_test.test__TypeHint__from_newtype",
    "تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_قائمة_تيمبلاتيزيد": "typeapi.typehint_test.test__TypeHint__list_templatized",
    "تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_قائمة_جينيريك": "typeapi.typehint_test.test__TypeHint__list_generic",
    "تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_قائمة_سبيسياليزيد": "typeapi.typehint_test.test__TypeHint__list_specialized",
    "تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_كاتشينج_سام_ناميد_نوع_هينتس": "typeapi.typehint_test.test__TypeHint__caching_same_named_type_hints",
    "تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_كوستوم_جينيريك_كلاس": "typeapi.typehint_test.test__TypeHint__custom_generic_class",
    "تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_ليتيرال": "typeapi.typehint_test.test__TypeHint__literal",
    "تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_ناتيف_صف_نوع": "typeapi.typehint_test.test__TypeHint__native_tuple_type",
    "تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_ويث_كلاس_فار": "typeapi.typehint_test.test__TypeHint__with_ClassVar",
    "تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_ويث_نوع_الياس": "typeapi.typehint_test.test__TypeHint__with_TypeAlias",
    "تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_يفالوات": "typeapi.typehint_test.test__TypeHint__evaluate",
    "تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_يفالوات_ريكورسيف": "typeapi.typehint_test.test__TypeHint__evaluate_recursive",
    "تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_يفالوات_فوروارد_ريفيرينك_عند_كلاس_ليفيل": "typeapi.typehint_test.test__TypeHint__evaluate_forward_reference_on_class_level",
    "تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_يفالوات_ويث_كوستوم_مابينج": "typeapi.typehint_test.test__TypeHint__evaluate_with_custom_mapping",
    "تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_يمبتي_صف": "typeapi.typehint_test.test__TypeHint__empty_tuple",
    "تيبيبي_تيبيهينت_صف_نوع_هينت": "typeapi.typehint.TupleTypeHint",
    "تيبيبي_تيبيهينت_فوروارد_ريف_نوع_هينت": "typeapi.typehint.ForwardRefTypeHint",
    "تيبيبي_تيبيهينت_فوروارد_ريف_نوع_هينت_باراميتيريز": "typeapi.typehint.ForwardRefTypeHint.parameterize",
    "تيبيبي_تيبيهينت_فوروارد_ريف_نوع_هينت_يفالوات": "typeapi.typehint.ForwardRefTypeHint.evaluate",
    "تيبيبي_تيبيهينت_كلاس_فار_نوع_هينت": "typeapi.typehint.ClassVarTypeHint",
    "تيبيبي_تيبيهينت_كلاس_نوع_هينت": "typeapi.typehint.ClassTypeHint",
    "تيبيبي_تيبيهينت_كلاس_نوع_هينت_باراميتيريز": "typeapi.typehint.ClassTypeHint.parameterize",
    "تيبيبي_تيبيهينت_كلاس_نوع_هينت_جلب_باراميتير_طبّق": "typeapi.typehint.ClassTypeHint.get_parameter_map",
    "تيبيبي_تيبيهينت_كلاس_نوع_هينت_ريكورس_باسيس": "typeapi.typehint.ClassTypeHint.recurse_bases",
    "تيبيبي_تيبيهينت_ليتيرال_نوع_هينت": "typeapi.typehint.LiteralTypeHint",
    "تيبيبي_تيبيهينت_ليتيرال_نوع_هينت_باراميتيريز": "typeapi.typehint.LiteralTypeHint.parameterize",
    "تيبيبي_تيبيهينت_نوع_الياس_نوع_هينت": "typeapi.typehint.TypeAliasTypeHint",
    "تيبيبي_تيبيهينت_نوع_فار_نوع_هينت": "typeapi.typehint.TypeVarTypeHint",
    "تيبيبي_تيبيهينت_نوع_فار_نوع_هينت_باراميتيريز": "typeapi.typehint.TypeVarTypeHint.parameterize",
    "تيبيبي_تيبيهينت_نوع_فار_نوع_هينت_يفالوات": "typeapi.typehint.TypeVarTypeHint.evaluate",
    "تيبيبي_تيبيهينت_نوع_هينت": "typeapi.typehint.TypeHint",
    "تيبيبي_تيبيهينت_نوع_هينت_باراميتيريز": "typeapi.typehint.TypeHint.parameterize",
    "تيبيبي_تيبيهينت_نوع_هينت_جلب_كونتيكست": "typeapi.typehint.TypeHint.get_context",
    "تيبيبي_تيبيهينت_نوع_هينت_يفالوات": "typeapi.typehint.TypeHint.evaluate",
    "تيبيبي_فوتور_استريوريت_تيست_إلى_ساورك": "typeapi.future.astrewrite_test.to_source",
    "تيبيبي_فوتور_استريوريت_تيست_تيست_ريوريت_يكسبر_ديلس_ويث_ليتيرالس": "typeapi.future.astrewrite_test.test__rewrite_expr__deals_with_literals",
    "تيبيبي_فوتور_استريوريت_ديناميك_لوكوب_ريوريتير": "typeapi.future.astrewrite.DynamicLookupRewriter",
    "تيبيبي_فوتور_استريوريت_ديناميك_لوكوب_ريوريتير_فيسيت": "typeapi.future.astrewrite.DynamicLookupRewriter.visit",
    "تيبيبي_فوتور_استريوريت_ديناميك_لوكوب_ريوريتير_فيسيت_اسم": "typeapi.future.astrewrite.DynamicLookupRewriter.visit_Name",
    "تيبيبي_فوتور_استريوريت_ديناميك_لوكوب_ريوريتير_فيسيت_اسيجن": "typeapi.future.astrewrite.DynamicLookupRewriter.visit_Assign",
    "تيبيبي_فوتور_استريوريت_ديناميك_لوكوب_ريوريتير_فيسيت_فور": "typeapi.future.astrewrite.DynamicLookupRewriter.visit_For",
    "تيبيبي_فوتور_استريوريت_ديناميك_لوكوب_ريوريتير_فيسيت_فونكتيون_ديف": "typeapi.future.astrewrite.DynamicLookupRewriter.visit_FunctionDef",
    "تيبيبي_فوتور_استريوريت_ديناميك_لوكوب_ريوريتير_فيسيت_كلاس_ديف": "typeapi.future.astrewrite.DynamicLookupRewriter.visit_ClassDef",
    "تيبيبي_فوتور_استريوريت_ديناميك_لوكوب_ريوريتير_فيسيت_يمبورت": "typeapi.future.astrewrite.DynamicLookupRewriter.visit_Import",
    "تيبيبي_فوتور_استريوريت_ديناميك_لوكوب_ريوريتير_فيسيت_يمبورت_فروم": "typeapi.future.astrewrite.DynamicLookupRewriter.visit_ImportFrom",
    "تيبيبي_فوتور_استريوريت_ريوريت_يكسبر": "typeapi.future.astrewrite.rewrite_expr",
    "تيبيبي_فوتور_استريوريت_ريوريت_يكسبر_إلى_است": "typeapi.future.astrewrite.rewrite_expr_to_ast",
    "تيبيبي_فوتور_فاك_تيست_تيست_فاك_هينت_اتحاد": "typeapi.future.fake_test.test__FakeHint__union",
    "تيبيبي_فوتور_فاك_تيست_تيست_فاك_هينت_جيتاتر": "typeapi.future.fake_test.test__FakeHint__getattr",
    "تيبيبي_فوتور_فاك_تيست_تيست_فاك_هينت_سوبسكريبت": "typeapi.future.fake_test.test__FakeHint__subscript",
    "تيبيبي_فوتور_فاك_تيست_تيست_فاك_هينت_فروم_كونستانت": "typeapi.future.fake_test.test__FakeHint__from_constant",
    "تيبيبي_فوتور_فاك_تيست_تيست_فاك_هينت_كالابل": "typeapi.future.fake_test.test__FakeHint__callable",
    "تيبيبي_فوتور_فاك_تيست_تيست_فاك_هينت_وبتيونال": "typeapi.future.fake_test.test__FakeHint__Optional",
    "تيبيبي_فوتور_فاك_تيست_تيست_فاك_هينت_يفالوات": "typeapi.future.fake_test.test__FakeHint__evaluate",
    "تيبيبي_فوتور_فاك_فاك_بروفيدير": "typeapi.future.fake.FakeProvider",
    "تيبيبي_فوتور_فاك_فاك_بروفيدير_يكسيكوت": "typeapi.future.fake.FakeProvider.execute",
    "تيبيبي_فوتور_فاك_فاك_هينت": "typeapi.future.fake.FakeHint",
    "تيبيبي_فوتور_فاك_فاك_هينت_يفالوات": "typeapi.future.fake.FakeHint.evaluate",
    "تيبيبي_وتيلس_تيبيد_قاموس_بروتوكول": "typeapi.utils.TypedDictProtocol",
    "تيبيبي_وتيلس_تيست_تيست_تيبينج_أي_ينتروسبيكتيون": "typeapi.utils_test.test__typing_Any__introspection",
    "تيبيبي_وتيلس_تيست_تيست_تيبينج_اتحاد_ينتروسبيكتيون": "typeapi.utils_test.test__typing_Union__introspection",
    "تيبيبي_وتيلس_تيست_تيست_تيبينج_انوتاتيد_ينتروسبيكتيون": "typeapi.utils_test.test__typing_Annotated__introspection",
    "تيبيبي_وتيلس_تيست_تيست_تيبينج_جينيريك_كلاس_هيرارتشي": "typeapi.utils_test.test__typing_Generic__class_hierarchy",
    "تيبيبي_وتيلس_تيست_تيست_تيبينج_جينيريك_ينتروسبيكتيون": "typeapi.utils_test.test__typing_Generic__introspection",
    "تيبيبي_وتيلس_تيست_تيست_تيبينج_قائمة_ينتروسبيكتيون": "typeapi.utils_test.test__typing_List__introspection",
    "تيبيبي_وتيلس_تيست_تيست_تيبينج_كوليكتيون_وريجين": "typeapi.utils_test.test__typing_Collection__origin",
    "تيبيبي_وتيلس_تيست_تيست_تيبينج_ليتيرال_ينتروسبيكتيون": "typeapi.utils_test.test__typing_Literal__introspection",
    "تيبيبي_وتيلس_تيست_تيست_جلب_انوتاتيونس_دويس_نوت_يفالوات_سترينجس": "typeapi.utils_test.test__get_annotations__does_not_evaluate_strings",
    "تيبيبي_وتيلس_تيست_تيست_جلب_انوتاتيونس_كان_يفالوات_فوتور_نوع_هينتس": "typeapi.utils_test.test__get_annotations__can_evaluate_future_type_hints",
    "تيبيبي_وتيلس_تيست_تيست_جلب_انوتاتيونس_يفالوات_فوروارد_ريفيرينسيس_عند_كلاس_ليفيل": "typeapi.utils_test.test__get_annotations__evaluate_forward_references_on_class_level",
    "تيبيبي_وتيلس_تيست_تيست_جلب_انوتاتيونس_ينكلوديس_باسيس": "typeapi.utils_test.test__get_annotations__includes_bases",
    "تيبيبي_وتيلس_تيست_تيست_جلب_سوبسكريبتابل_نوع_هينت_فروم_وريجين": "typeapi.utils_test.test__get_subscriptable_type_hint_from_origin",
    "تيبيبي_وتيلس_تيست_تيست_صحيح_ينتروسبيكتيون": "typeapi.utils_test.test__int__introspection",
    "تيبيبي_وتيلس_تيست_تيست_فوروارد_ريف_ينتروسبيكتيون": "typeapi.utils_test.test__ForwardRef__introspection",
    "تيبيبي_وتيلس_تيست_تيست_فوروارد_ريف_ينتروسبيكتيون_ين_وثير_نوع": "typeapi.utils_test.test__ForwardRef__introspection_in_other_type",
    "تيبيبي_وتيلس_تيست_تيست_مابينج_أنواع_ينتروسبيكتيون": "typeapi.utils_test.test__mapping_types__introspection",
    "تيبيبي_وتيلس_تيست_تيست_نوع_فار_ينتروسبيكتيون": "typeapi.utils_test.test__TypeVar__introspection",
    "تيبيبي_وتيلس_جديد_نوع_P": "typeapi.utils.NewTypeP",
    "تيبيبي_وتيلس_جلب_انوتاتيونس": "typeapi.utils.get_annotations",
    "تيبيبي_وتيلس_جلب_سوبسكريبتابل_نوع_هينت_فروم_وريجين": "typeapi.utils.get_subscriptable_type_hint_from_origin",
    "تيبيبي_وتيلس_جلب_نوع_فار_فروم_نص_ريبر": "typeapi.utils.get_type_var_from_string_repr",
    "تيبيبي_وتيلس_جلب_نوع_هينت_ارجس": "typeapi.utils.get_type_hint_args",
    "تيبيبي_وتيلس_جلب_نوع_هينت_باراميتيرس": "typeapi.utils.get_type_hint_parameters",
    "تيبيبي_وتيلس_جلب_نوع_هينت_وريجين_ور_لاشيء": "typeapi.utils.get_type_hint_origin_or_none",
    "تيبيبي_وتيلس_جلب_نوع_هينت_وريجينال_باسيس": "typeapi.utils.get_type_hint_original_bases",
    "تيبيبي_وتيلس_هل_أي_ديسكريبتور": "typeapi.utils.is_any_descriptor",
    "تيبيبي_وتيلس_هل_تيبيد_قاموس": "typeapi.utils.is_typed_dict",
    "تيبيبي_وتيلس_هل_جديد_نوع": "typeapi.utils.is_new_type",
    "تيبيبي_وتيلس_يملك_جيتيتيم": "typeapi.utils.HasGetitem",
}

TYPEAPI_CONSTS = {
    "تيبيبي_تيبيهينت_تيست_IS_بيثون_AT_LEAST_3_10": "typeapi.typehint_test.IS_PYTHON_AT_LEAST_3_10",
    "تيبيبي_وتيلس_IS_بيثون_AT_LAST_3_14": "typeapi.utils.IS_PYTHON_AT_LAST_3_14",
    "تيبيبي_وتيلس_IS_بيثون_AT_LAST_3_6": "typeapi.utils.IS_PYTHON_AT_LAST_3_6",
    "تيبيبي_وتيلس_IS_بيثون_AT_LAST_3_8": "typeapi.utils.IS_PYTHON_AT_LAST_3_8",
    "تيبيبي_وتيلس_IS_بيثون_AT_LEAST_3_10": "typeapi.utils.IS_PYTHON_AT_LEAST_3_10",
    "تيبيبي_وتيلس_IS_بيثون_AT_LEAST_3_7": "typeapi.utils.IS_PYTHON_AT_LEAST_3_7",
    "تيبيبي_وتيلس_IS_بيثون_AT_LEAST_3_9": "typeapi.utils.IS_PYTHON_AT_LEAST_3_9",
    "تيبيبي_وتيلس_تيست_IS_بيثون_AT_LAST_3_14": "typeapi.utils_test.IS_PYTHON_AT_LAST_3_14",
    "تيبيبي_وتيلس_تيست_IS_بيثون_AT_LEAST_3_7": "typeapi.utils_test.IS_PYTHON_AT_LEAST_3_7",
    "تيبيبي_وتيلس_تيست_IS_بيثون_AT_LEAST_3_9": "typeapi.utils_test.IS_PYTHON_AT_LEAST_3_9",
}

IMPORT_MODULES = ['typeapi', 'typeapi.backport.inspect', 'typeapi.future.astrewrite', 'typeapi.future.astrewrite_test', 'typeapi.future.fake', 'typeapi.future.fake_test', 'typeapi.typehint', 'typeapi.typehint_test', 'typeapi.utils', 'typeapi.utils_test']
IMPORT_CHECK = r"(?<![\w.])(?:typeapi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TYPEAPI_HELP = [
    "# typeapi - مكتبة typeapi للغة APL",
]

_TYPEAPI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _typeapi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TYPEAPI_CONSTS:
        return TYPEAPI_CONSTS[word]
    if word in TYPEAPI_FUNCS:
        return TYPEAPI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TYPEAPI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TYPEAPI_TOKEN.sub(_typeapi_replace, text)
