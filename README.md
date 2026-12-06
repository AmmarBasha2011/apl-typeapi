# مكتبة typeapi للغة APL

مكتبة typeapi للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `typeapi`.

## التثبيت

```
عمار مكتبة تحميل typeapi
```

أو من داخل مشروعك:

```apl
استورد typeapi
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `typeapi`، فلازم تكون متسطبة:

```
pip install typeapi
```

## الكلمات اللي بتضيفها

**126 عنصراً عربياً** (الدوال: 116، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تيبيبي_باكبورت_ينسبيكت_جلب_انوتاتيونس` | `typeapi.backport.inspect.get_annotations` | دالة |
| `تيبيبي_تيبيهينت_اتحاد_نوع_هينت` | `typeapi.typehint.UnionTypeHint` | دالة |
| `تيبيبي_تيبيهينت_اتحاد_نوع_هينت_ويثاوت_لاشيء_نوع` | `typeapi.typehint.UnionTypeHint.without_none_type` | دالة |
| `تيبيبي_تيبيهينت_اتحاد_نوع_هينت_يملك_لاشيء_نوع` | `typeapi.typehint.UnionTypeHint.has_none_type` | دالة |
| `تيبيبي_تيبيهينت_انوتاتيد_نوع_هينت` | `typeapi.typehint.AnnotatedTypeHint` | دالة |
| `تيبيبي_تيبيهينت_تيست_تيست_اتحاد_نوع_هينت_لاشيء_نوع` | `typeapi.typehint_test.test__UnionTypeHint__none_type` | دالة |
| `تيبيبي_تيبيهينت_تيست_تيست_كلاس_فار_نوع_هينت_انسخ_ويث_ارجس` | `typeapi.typehint_test.test__ClassVarTypeHint__copy_with_args` | دالة |
| `تيبيبي_تيبيهينت_تيست_تيست_كلاس_نوع_هينت_باراميتريز` | `typeapi.typehint_test.test__ClassTypeHint__parametrize` | دالة |
| `تيبيبي_تيبيهينت_تيست_تيست_كلاس_نوع_هينت_جينيريك_كلاس_هيرارتشي` | `typeapi.typehint_test.test__ClassTypeHint__generic_class_hierarchy` | دالة |
| `تيبيبي_تيبيهينت_تيست_تيست_كلاس_نوع_هينت_ريكورس_باسيس_جينيريك` | `typeapi.typehint_test.test__ClassTypeHint__recurse_bases_generic` | دالة |
| `تيبيبي_تيبيهينت_تيست_تيست_كلاس_نوع_هينت_ريكورس_باسيس_فور_قائمة_سوبكلاس` | `typeapi.typehint_test.test__ClassTypeHint__recurse_bases_for_list_subclass` | دالة |
| `تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_أي` | `typeapi.typehint_test.test__TypeHint__any` | دالة |
| `تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_اتحاد` | `typeapi.typehint_test.test__TypeHint__union` | دالة |
| `تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_انوتاتيد` | `typeapi.typehint_test.test__TypeHint__annotated` | دالة |
| `تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_باراميتيريزيد_أنواع` | `typeapi.typehint_test.test__TypeHint__parameterized_types` | دالة |
| `تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_تو_عناصر` | `typeapi.typehint_test.test__TypeHint__two_items` | دالة |
| `تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_ريبيتيد` | `typeapi.typehint_test.test__TypeHint__repeated` | دالة |
| `تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_سينجل_عنصر` | `typeapi.typehint_test.test__TypeHint__single_item` | دالة |
| `تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_صحيح` | `typeapi.typehint_test.test__TypeHint__int` | دالة |
| `تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_صف_يفالوات` | `typeapi.typehint_test.test__TypeHint__tuple_evaluate` | دالة |
| `تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_فروم_جينيريك_ويث_ونباوند_تيبيفار` | `typeapi.typehint_test.test__TypeHint__from_generic_with_unbound_typevar` | دالة |
| `تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_فروم_فوتور_سينتاكس_فوروارد_ريف_اتحاد` | `typeapi.typehint_test.test__TypeHint__from_future_syntax_ForwardRef_union` | دالة |
| `تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_فروم_فوتور_سينتاكس_فوروارد_ريف_بويلتين_سوبسكريبت` | `typeapi.typehint_test.test__TypeHint__from_future_syntax_ForwardRef_builtin_subscript` | دالة |
| `تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_فروم_فوروارد_ريف_ويث_ليتيرال` | `typeapi.typehint_test.test__TypeHint__from_ForwardRef_with_literal` | دالة |
| `تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_فروم_فوروارد_ريف_ينستانك` | `typeapi.typehint_test.test__TypeHint__from_ForwardRef_instance` | دالة |
| `تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_فروم_نص` | `typeapi.typehint_test.test__TypeHint__from_string` | دالة |
| `تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_فروم_نوع_فار` | `typeapi.typehint_test.test__TypeHint__from_TypeVar` | دالة |
| `تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_فروم_نيوتيب` | `typeapi.typehint_test.test__TypeHint__from_newtype` | دالة |
| `تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_قائمة_تيمبلاتيزيد` | `typeapi.typehint_test.test__TypeHint__list_templatized` | دالة |
| `تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_قائمة_جينيريك` | `typeapi.typehint_test.test__TypeHint__list_generic` | دالة |
| `تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_قائمة_سبيسياليزيد` | `typeapi.typehint_test.test__TypeHint__list_specialized` | دالة |
| `تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_كاتشينج_سام_ناميد_نوع_هينتس` | `typeapi.typehint_test.test__TypeHint__caching_same_named_type_hints` | دالة |
| `تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_كوستوم_جينيريك_كلاس` | `typeapi.typehint_test.test__TypeHint__custom_generic_class` | دالة |
| `تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_ليتيرال` | `typeapi.typehint_test.test__TypeHint__literal` | دالة |
| `تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_ناتيف_صف_نوع` | `typeapi.typehint_test.test__TypeHint__native_tuple_type` | دالة |
| `تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_ويث_كلاس_فار` | `typeapi.typehint_test.test__TypeHint__with_ClassVar` | دالة |
| `تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_ويث_نوع_الياس` | `typeapi.typehint_test.test__TypeHint__with_TypeAlias` | دالة |
| `تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_يفالوات` | `typeapi.typehint_test.test__TypeHint__evaluate` | دالة |
| `تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_يفالوات_ريكورسيف` | `typeapi.typehint_test.test__TypeHint__evaluate_recursive` | دالة |
| `تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_يفالوات_فوروارد_ريفيرينك_عند_كلاس_ليفيل` | `typeapi.typehint_test.test__TypeHint__evaluate_forward_reference_on_class_level` | دالة |
| `تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_يفالوات_ويث_كوستوم_مابينج` | `typeapi.typehint_test.test__TypeHint__evaluate_with_custom_mapping` | دالة |
| `تيبيبي_تيبيهينت_تيست_تيست_نوع_هينت_يمبتي_صف` | `typeapi.typehint_test.test__TypeHint__empty_tuple` | دالة |
| `تيبيبي_تيبيهينت_صف_نوع_هينت` | `typeapi.typehint.TupleTypeHint` | دالة |
| `تيبيبي_تيبيهينت_فوروارد_ريف_نوع_هينت` | `typeapi.typehint.ForwardRefTypeHint` | دالة |
| `تيبيبي_تيبيهينت_فوروارد_ريف_نوع_هينت_باراميتيريز` | `typeapi.typehint.ForwardRefTypeHint.parameterize` | دالة |
| `تيبيبي_تيبيهينت_فوروارد_ريف_نوع_هينت_يفالوات` | `typeapi.typehint.ForwardRefTypeHint.evaluate` | دالة |
| `تيبيبي_تيبيهينت_كلاس_فار_نوع_هينت` | `typeapi.typehint.ClassVarTypeHint` | دالة |
| `تيبيبي_تيبيهينت_كلاس_نوع_هينت` | `typeapi.typehint.ClassTypeHint` | دالة |
| `تيبيبي_تيبيهينت_كلاس_نوع_هينت_باراميتيريز` | `typeapi.typehint.ClassTypeHint.parameterize` | دالة |
| `تيبيبي_تيبيهينت_كلاس_نوع_هينت_جلب_باراميتير_طبّق` | `typeapi.typehint.ClassTypeHint.get_parameter_map` | دالة |
| `تيبيبي_تيبيهينت_كلاس_نوع_هينت_ريكورس_باسيس` | `typeapi.typehint.ClassTypeHint.recurse_bases` | دالة |
| `تيبيبي_تيبيهينت_ليتيرال_نوع_هينت` | `typeapi.typehint.LiteralTypeHint` | دالة |
| `تيبيبي_تيبيهينت_ليتيرال_نوع_هينت_باراميتيريز` | `typeapi.typehint.LiteralTypeHint.parameterize` | دالة |
| `تيبيبي_تيبيهينت_نوع_الياس_نوع_هينت` | `typeapi.typehint.TypeAliasTypeHint` | دالة |
| `تيبيبي_تيبيهينت_نوع_فار_نوع_هينت` | `typeapi.typehint.TypeVarTypeHint` | دالة |
| `تيبيبي_تيبيهينت_نوع_فار_نوع_هينت_باراميتيريز` | `typeapi.typehint.TypeVarTypeHint.parameterize` | دالة |
| `تيبيبي_تيبيهينت_نوع_فار_نوع_هينت_يفالوات` | `typeapi.typehint.TypeVarTypeHint.evaluate` | دالة |
| `تيبيبي_تيبيهينت_نوع_هينت` | `typeapi.typehint.TypeHint` | دالة |
| `تيبيبي_تيبيهينت_نوع_هينت_باراميتيريز` | `typeapi.typehint.TypeHint.parameterize` | دالة |
| `تيبيبي_تيبيهينت_نوع_هينت_جلب_كونتيكست` | `typeapi.typehint.TypeHint.get_context` | دالة |
| `تيبيبي_تيبيهينت_نوع_هينت_يفالوات` | `typeapi.typehint.TypeHint.evaluate` | دالة |
| `تيبيبي_فوتور_استريوريت_تيست_إلى_ساورك` | `typeapi.future.astrewrite_test.to_source` | دالة |
| `تيبيبي_فوتور_استريوريت_تيست_تيست_ريوريت_يكسبر_ديلس_ويث_ليتيرالس` | `typeapi.future.astrewrite_test.test__rewrite_expr__deals_with_literals` | دالة |
| `تيبيبي_فوتور_استريوريت_ديناميك_لوكوب_ريوريتير` | `typeapi.future.astrewrite.DynamicLookupRewriter` | دالة |
| `تيبيبي_فوتور_استريوريت_ديناميك_لوكوب_ريوريتير_فيسيت` | `typeapi.future.astrewrite.DynamicLookupRewriter.visit` | دالة |
| `تيبيبي_فوتور_استريوريت_ديناميك_لوكوب_ريوريتير_فيسيت_اسم` | `typeapi.future.astrewrite.DynamicLookupRewriter.visit_Name` | دالة |
| `تيبيبي_فوتور_استريوريت_ديناميك_لوكوب_ريوريتير_فيسيت_اسيجن` | `typeapi.future.astrewrite.DynamicLookupRewriter.visit_Assign` | دالة |
| `تيبيبي_فوتور_استريوريت_ديناميك_لوكوب_ريوريتير_فيسيت_فور` | `typeapi.future.astrewrite.DynamicLookupRewriter.visit_For` | دالة |
| `تيبيبي_فوتور_استريوريت_ديناميك_لوكوب_ريوريتير_فيسيت_فونكتيون_ديف` | `typeapi.future.astrewrite.DynamicLookupRewriter.visit_FunctionDef` | دالة |
| `تيبيبي_فوتور_استريوريت_ديناميك_لوكوب_ريوريتير_فيسيت_كلاس_ديف` | `typeapi.future.astrewrite.DynamicLookupRewriter.visit_ClassDef` | دالة |
| `تيبيبي_فوتور_استريوريت_ديناميك_لوكوب_ريوريتير_فيسيت_يمبورت` | `typeapi.future.astrewrite.DynamicLookupRewriter.visit_Import` | دالة |
| `تيبيبي_فوتور_استريوريت_ديناميك_لوكوب_ريوريتير_فيسيت_يمبورت_فروم` | `typeapi.future.astrewrite.DynamicLookupRewriter.visit_ImportFrom` | دالة |
| `تيبيبي_فوتور_استريوريت_ريوريت_يكسبر` | `typeapi.future.astrewrite.rewrite_expr` | دالة |
| `تيبيبي_فوتور_استريوريت_ريوريت_يكسبر_إلى_است` | `typeapi.future.astrewrite.rewrite_expr_to_ast` | دالة |
| `تيبيبي_فوتور_فاك_تيست_تيست_فاك_هينت_اتحاد` | `typeapi.future.fake_test.test__FakeHint__union` | دالة |
| `تيبيبي_فوتور_فاك_تيست_تيست_فاك_هينت_جيتاتر` | `typeapi.future.fake_test.test__FakeHint__getattr` | دالة |
| `تيبيبي_فوتور_فاك_تيست_تيست_فاك_هينت_سوبسكريبت` | `typeapi.future.fake_test.test__FakeHint__subscript` | دالة |
| `تيبيبي_فوتور_فاك_تيست_تيست_فاك_هينت_فروم_كونستانت` | `typeapi.future.fake_test.test__FakeHint__from_constant` | دالة |
| `تيبيبي_فوتور_فاك_تيست_تيست_فاك_هينت_كالابل` | `typeapi.future.fake_test.test__FakeHint__callable` | دالة |
| `تيبيبي_فوتور_فاك_تيست_تيست_فاك_هينت_وبتيونال` | `typeapi.future.fake_test.test__FakeHint__Optional` | دالة |
| `تيبيبي_فوتور_فاك_تيست_تيست_فاك_هينت_يفالوات` | `typeapi.future.fake_test.test__FakeHint__evaluate` | دالة |
| `تيبيبي_فوتور_فاك_فاك_بروفيدير` | `typeapi.future.fake.FakeProvider` | دالة |
| `تيبيبي_فوتور_فاك_فاك_بروفيدير_يكسيكوت` | `typeapi.future.fake.FakeProvider.execute` | دالة |
| `تيبيبي_فوتور_فاك_فاك_هينت` | `typeapi.future.fake.FakeHint` | دالة |
| `تيبيبي_فوتور_فاك_فاك_هينت_يفالوات` | `typeapi.future.fake.FakeHint.evaluate` | دالة |
| `تيبيبي_وتيلس_تيبيد_قاموس_بروتوكول` | `typeapi.utils.TypedDictProtocol` | دالة |
| `تيبيبي_وتيلس_تيست_تيست_تيبينج_أي_ينتروسبيكتيون` | `typeapi.utils_test.test__typing_Any__introspection` | دالة |
| `تيبيبي_وتيلس_تيست_تيست_تيبينج_اتحاد_ينتروسبيكتيون` | `typeapi.utils_test.test__typing_Union__introspection` | دالة |
| `تيبيبي_وتيلس_تيست_تيست_تيبينج_انوتاتيد_ينتروسبيكتيون` | `typeapi.utils_test.test__typing_Annotated__introspection` | دالة |
| `تيبيبي_وتيلس_تيست_تيست_تيبينج_جينيريك_كلاس_هيرارتشي` | `typeapi.utils_test.test__typing_Generic__class_hierarchy` | دالة |
| `تيبيبي_وتيلس_تيست_تيست_تيبينج_جينيريك_ينتروسبيكتيون` | `typeapi.utils_test.test__typing_Generic__introspection` | دالة |
| `تيبيبي_وتيلس_تيست_تيست_تيبينج_قائمة_ينتروسبيكتيون` | `typeapi.utils_test.test__typing_List__introspection` | دالة |
| `تيبيبي_وتيلس_تيست_تيست_تيبينج_كوليكتيون_وريجين` | `typeapi.utils_test.test__typing_Collection__origin` | دالة |
| `تيبيبي_وتيلس_تيست_تيست_تيبينج_ليتيرال_ينتروسبيكتيون` | `typeapi.utils_test.test__typing_Literal__introspection` | دالة |
| `تيبيبي_وتيلس_تيست_تيست_جلب_انوتاتيونس_دويس_نوت_يفالوات_سترينجس` | `typeapi.utils_test.test__get_annotations__does_not_evaluate_strings` | دالة |
| `تيبيبي_وتيلس_تيست_تيست_جلب_انوتاتيونس_كان_يفالوات_فوتور_نوع_هينتس` | `typeapi.utils_test.test__get_annotations__can_evaluate_future_type_hints` | دالة |
| `تيبيبي_وتيلس_تيست_تيست_جلب_انوتاتيونس_يفالوات_فوروارد_ريفيرينسيس_عند_كلاس_ليفيل` | `typeapi.utils_test.test__get_annotations__evaluate_forward_references_on_class_level` | دالة |
| `تيبيبي_وتيلس_تيست_تيست_جلب_انوتاتيونس_ينكلوديس_باسيس` | `typeapi.utils_test.test__get_annotations__includes_bases` | دالة |
| `تيبيبي_وتيلس_تيست_تيست_جلب_سوبسكريبتابل_نوع_هينت_فروم_وريجين` | `typeapi.utils_test.test__get_subscriptable_type_hint_from_origin` | دالة |
| `تيبيبي_وتيلس_تيست_تيست_صحيح_ينتروسبيكتيون` | `typeapi.utils_test.test__int__introspection` | دالة |
| `تيبيبي_وتيلس_تيست_تيست_فوروارد_ريف_ينتروسبيكتيون` | `typeapi.utils_test.test__ForwardRef__introspection` | دالة |
| `تيبيبي_وتيلس_تيست_تيست_فوروارد_ريف_ينتروسبيكتيون_ين_وثير_نوع` | `typeapi.utils_test.test__ForwardRef__introspection_in_other_type` | دالة |
| `تيبيبي_وتيلس_تيست_تيست_مابينج_أنواع_ينتروسبيكتيون` | `typeapi.utils_test.test__mapping_types__introspection` | دالة |
| `تيبيبي_وتيلس_تيست_تيست_نوع_فار_ينتروسبيكتيون` | `typeapi.utils_test.test__TypeVar__introspection` | دالة |
| `تيبيبي_وتيلس_جديد_نوع_P` | `typeapi.utils.NewTypeP` | دالة |
| `تيبيبي_وتيلس_جلب_انوتاتيونس` | `typeapi.utils.get_annotations` | دالة |
| `تيبيبي_وتيلس_جلب_سوبسكريبتابل_نوع_هينت_فروم_وريجين` | `typeapi.utils.get_subscriptable_type_hint_from_origin` | دالة |
| `تيبيبي_وتيلس_جلب_نوع_فار_فروم_نص_ريبر` | `typeapi.utils.get_type_var_from_string_repr` | دالة |
| `تيبيبي_وتيلس_جلب_نوع_هينت_ارجس` | `typeapi.utils.get_type_hint_args` | دالة |
| `تيبيبي_وتيلس_جلب_نوع_هينت_باراميتيرس` | `typeapi.utils.get_type_hint_parameters` | دالة |
| `تيبيبي_وتيلس_جلب_نوع_هينت_وريجين_ور_لاشيء` | `typeapi.utils.get_type_hint_origin_or_none` | دالة |
| `تيبيبي_وتيلس_جلب_نوع_هينت_وريجينال_باسيس` | `typeapi.utils.get_type_hint_original_bases` | دالة |
| `تيبيبي_وتيلس_هل_أي_ديسكريبتور` | `typeapi.utils.is_any_descriptor` | دالة |
| `تيبيبي_وتيلس_هل_تيبيد_قاموس` | `typeapi.utils.is_typed_dict` | دالة |
| `تيبيبي_وتيلس_هل_جديد_نوع` | `typeapi.utils.is_new_type` | دالة |
| `تيبيبي_وتيلس_يملك_جيتيتيم` | `typeapi.utils.HasGetitem` | دالة |
| `تيبيبي_تيبيهينت_تيست_IS_بيثون_AT_LEAST_3_10` | `typeapi.typehint_test.IS_PYTHON_AT_LEAST_3_10` | ثابت |
| `تيبيبي_وتيلس_IS_بيثون_AT_LAST_3_14` | `typeapi.utils.IS_PYTHON_AT_LAST_3_14` | ثابت |
| `تيبيبي_وتيلس_IS_بيثون_AT_LAST_3_6` | `typeapi.utils.IS_PYTHON_AT_LAST_3_6` | ثابت |
| `تيبيبي_وتيلس_IS_بيثون_AT_LAST_3_8` | `typeapi.utils.IS_PYTHON_AT_LAST_3_8` | ثابت |
| `تيبيبي_وتيلس_IS_بيثون_AT_LEAST_3_10` | `typeapi.utils.IS_PYTHON_AT_LEAST_3_10` | ثابت |
| `تيبيبي_وتيلس_IS_بيثون_AT_LEAST_3_7` | `typeapi.utils.IS_PYTHON_AT_LEAST_3_7` | ثابت |
| `تيبيبي_وتيلس_IS_بيثون_AT_LEAST_3_9` | `typeapi.utils.IS_PYTHON_AT_LEAST_3_9` | ثابت |
| `تيبيبي_وتيلس_تيست_IS_بيثون_AT_LAST_3_14` | `typeapi.utils_test.IS_PYTHON_AT_LAST_3_14` | ثابت |
| `تيبيبي_وتيلس_تيست_IS_بيثون_AT_LEAST_3_7` | `typeapi.utils_test.IS_PYTHON_AT_LEAST_3_7` | ثابت |
| `تيبيبي_وتيلس_تيست_IS_بيثون_AT_LEAST_3_9` | `typeapi.utils_test.IS_PYTHON_AT_LEAST_3_9` | ثابت |
