> built 2026-12-23 21:08 UTC from e6530c8 (master) · py2api 0.0.6. Details: build_info.json

# index.html.md

# py2api

Expose python objects to external clients with minimal effort.

## For the eager

py2api allows you to role out webservices (with flask) with minimal boilerplate.

To get started quickly, have a look at the examples, and play around with edits of them.

The main boilerplate here is writing code for input and output conversion. To help with this,
we provide some tools. Have a look at the output_trans.py and py2rest/input_trans.py modules,
especially the doctest, which should give you an idea of how to work it.

A webservice module assembled with py2api looks something like this:

```python
from mystuff import SystemService
from py2api import OutputTrans
from py2api.py2rest import InputTransWithAttrInURL

attr_list = ["ping", "status", "stop", "start", "restart"]

name = "/api/process/"
process = WebObjWrapper(
    obj_constructor=SystemService,
    obj_constructor_arg_names=["name"],
    permissible_attr=attr_list,
    input_trans=InputTransWithAttrInURL(trans_spec=None, attr_from_url=name + "(\w+)"),
    output_trans=OutputTrans(trans_spec=None),
    name=name,
    debug=0,
)

app = add_routes_to_app(
    app, routes={process.__name__ + attr: process for attr in attr_list}
)
```

Note the two trans_spec=None used when making the input_trans and output_trans arguments of
WebObjWrapper. There was no need to specify any special conversion there because the methods
we were wrapping here only used simple types (string, int, float, list).

But often, when faced with more complex types, specifying how to carry out conversion in each and every situation
constitutes a big part of the boilerplate.
We provide tools to do this through a mapping (dict) separate from the code.
This enables tools to be created to operate on this specification.
You can specify conversion verbosely, by specifying how every argument of every function should be converted.
If you’re the type, you can also do so concisely,
by specifying contextual rules involving the object’s names and types, etc. grouping conversion rules together.

Such a (more concise) conversion specification looks like this:

```python
from py2api.constants import _ATTR, _ARGNAME, _ELSE, _VALTYPE

def ensure_array(x):
    if not isinstance(x, ndarray):
        return array(x)
    return x

trans_spec = {
        _ATTR: {
            'this_attr': list,
            'other_attr': str,
            'yet_another_attr': {
                _VALTYPE: {
                    dict: lambda x: x
                },
                _ELSE: lambda x: {'result': x}
            }
        },
        _ARGNAME: {
            'sr': int,
            'ratio': float,
            'snips': list,
            'wf': ensure_array
        },
    }
}
```

See that the conversion function could be a builtin function like list, str, float, or int,
or could be a custom function, declared on the fly with a lambda, or refering to a function
declared elsewhere.

## Motivation

Say you have some functions, classes and/or whole modules that contain some functionality
that you’d like to expose as a webservice.
So you grab some python libary to do that. If you make your choice right, you won’t have
to deal with the nitty gritty details of receiving and sending web requests.
Say, you chose flask. Good choice. Known to have minimal boiler plate.
So now all you have to do make a module and do something like this…

```python
from blah import a_func_you_want_to_expose
@app.route("/a_func_you_want_to_expose/", methods=['GET'])
def _a_func_you_want_to_expose():
    # A whole bunch of boiler plate to get your arguments out
    # of the web request object, which could be in the url, the json, the data...
    # oh, and then you have to convert these all to python objects, 
    # because they're all simple types like strings, numbers and lists, 
    # you'll probably want to do some validation, perhaps add a few 
    # things that weren't really a concern of the original function, 
    # like logging, caching, providing some documentation/help, 
    # and then, oh, okay, you can call that function of yours now:

    results = a_func_you_want_to_expose(...the arguments...)

    # But wait, it's not finished! You'll need to convert these results 
    # to something that a web request can handle. Say a string or a json...
```

That’s all. Enjoyed it?

Now do that again, and again, and again, for every fooing object you want to expose.

Still enjoy it?

We didn’t. So we made py2api.

With py2api, you write the same boilerplate, but you only write it once.
In py2api you specify all the concerns of the routes you want elsewhere, a bit like
what OpenAPI does. But further, you have tools to reduce this specification to a set
of conventions and rules that define them. For example, if you use a variable called
“num” a lot, and most of the time it has to be an int, except in a few cases, your
specification has to be just that. It looks like this:

This whole py2api thing wasn’t only about minimizing the time spent on a boilerplate.

It’s also because separation of concerns is good, and in the above example,
concerns aren’t as separated as they could: You have conversion, validation, logging,
caching.

Also, because code reuse is good, and we don’t mean copy/pasting: You probably
have many arguments and types that show up in different places, and will end up writing,
or copy pasting, code to handle these many times. What if you made a mistake? You’ll have to
find all those copies and correct them all.

Minimizing what you have to write to get something done is good: There’s less places to look
for bugs.

Consistency is good.

Et cetera.


# api.html.md

# API reference

| [`py2api`](_autosummary/py2api.html.md#module-py2api)   | py2api: declarative construction of web-service APIs from Python objects.   |
|-------------------------------------------------------------------------|-----------------------------------------------------------------------------|


# _autosummary/py2api.html.md

# py2api

py2api: declarative construction of web-service APIs from Python objects.

Wrap a Python object (class, module, or instance) behind a permission-controlled
API surface, with pluggable input/output transformations. The [`py2api.py2rest`](_autosummary/py2api.py2rest.html.md#module-py2api.py2rest)
subpackage adds a Flask-based REST layer on top of the core wrappers.

### Modules

| [`constants`](_autosummary/py2api.constants.html.md#module-py2api.constants)           | Shared constant names and sentinel values used across py2api.                                                                                        |
|----------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`defaults`](_autosummary/py2api.defaults.html.md#module-py2api.defaults)             | Default values used across py2api.                                                                                                                   |
| [`errors`](_autosummary/py2api.errors.html.md#module-py2api.errors)                 | Exception types raised by py2api wrappers (client/attribute-access errors).                                                                          |
| [`obj_wrap`](_autosummary/py2api.obj_wrap.html.md#module-py2api.obj_wrap)             | Base module to wrap a "controller" class for a web service REST API.                                                                                 |
| [`output_trans`](_autosummary/py2api.output_trans.html.md#module-py2api.output_trans)     | Output transformation: build callables that convert the output of wrapped functions and methods (e.g. to JSON-serializable forms) for the API layer. |
| [`py2rest`](_autosummary/py2api.py2rest.html.md#module-py2api.py2rest)               | REST layer for py2api: wrap objects and modules behind a Flask web service.                                                                          |
| [`scrap_obj_wrap`](_autosummary/py2api.scrap_obj_wrap.html.md#module-py2api.scrap_obj_wrap) | Base module to wrap a "controller" class for a web service REST API.                                                                                 |
| [`util`](_autosummary/py2api.util.html.md#module-py2api.util)                     | Utilities for py2api: attribute-permission filters, docstring enhancement, and output-to-JSON conversion helpers used by the object wrappers.        |


# _autosummary/py2api.constants.html.md

# py2api.constants

Shared constant names and sentinel values used across py2api.

### Classes

| `TransNotFound`()   |    |
|---------------------|----|


# _autosummary/py2api.defaults.html.md

# py2api.defaults

Default values used across py2api.


# _autosummary/py2api.errors.html.md

# py2api.errors

Exception types raised by py2api wrappers (client/attribute-access errors).

### Exceptions

| [`BadRequest`](_autosummary/py2api.errors.html.md#py2api.errors.BadRequest)(message[, payload])               |    |
|-----------------------------------------------------------------------------------------------|----|
| [`ClientError`](_autosummary/py2api.errors.html.md#py2api.errors.ClientError)(message[, status_code, payload]) |    |
| [`Forbidden`](_autosummary/py2api.errors.html.md#py2api.errors.Forbidden)(message[, payload])                |    |
| [`ForbiddenAttribute`](_autosummary/py2api.errors.html.md#py2api.errors.ForbiddenAttribute)(attr[, payload])          |    |
| [`ForbiddenProperty`](_autosummary/py2api.errors.html.md#py2api.errors.ForbiddenProperty)(property[, payload])       |    |
| [`MissingAttribute`](_autosummary/py2api.errors.html.md#py2api.errors.MissingAttribute)([message, payload])         |    |

### *exception* py2api.errors.BadRequest(message, payload=None)

Bases: [`ClientError`](_autosummary/py2api.errors.html.md#py2api.errors.ClientError)

### *exception* py2api.errors.ClientError(message, status_code=None, payload=None)

Bases: [`Exception`](https://docs.python.org/3/builtins/exceptions.html#Exception)

### *exception* py2api.errors.Forbidden(message, payload=None)

Bases: [`ClientError`](_autosummary/py2api.errors.html.md#py2api.errors.ClientError)

### *exception* py2api.errors.ForbiddenAttribute(attr, payload=None)

Bases: [`Forbidden`](_autosummary/py2api.errors.html.md#py2api.errors.Forbidden)

### *exception* py2api.errors.ForbiddenProperty(property, payload=None)

Bases: [`Forbidden`](_autosummary/py2api.errors.html.md#py2api.errors.Forbidden)

### *exception* py2api.errors.MissingAttribute(message='No attribute (method or property) was specified.', payload=None)

Bases: [`BadRequest`](_autosummary/py2api.errors.html.md#py2api.errors.BadRequest)


# _autosummary/py2api.obj_wrap.html.md

# py2api.obj_wrap

Base module to wrap a “controller” class for a web service REST API.

This module is stripped to it’s minimal (but still powerful) functionality, containing only two imports from the
Python’s (2.7) standard library: re and json, and includes all necessary code in this single .py file.

Many useful utils to extend it’s functionality are included elsewhere so as to enable the deployment of
minimum-necessary code, crucial, for instance, for micro-services.

### Classes

| `ObjWrap`([obj_constructor, ...])   |    |
|-------------------------------------|----|


# _autosummary/py2api.output_trans.html.md

# py2api.output_trans

Output transformation: build callables that convert the output of wrapped
functions and methods (e.g. to JSON-serializable forms) for the API layer.

### Classes

| [`OutputTrans`](_autosummary/py2api.output_trans.html.md#py2api.output_trans.OutputTrans)([trans_spec])   | OutputTrans allows to flexibly define a callable object to convert the output of a function or method.   |
|------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------|

### *class* py2api.output_trans.OutputTrans(trans_spec=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

OutputTrans allows to flexibly define a callable object to convert the output of a function or method.

For more information, see InputTrans


# _autosummary/py2api.py2rest.html.md

# py2api.py2rest

REST layer for py2api: wrap objects and modules behind a Flask web service.

### Modules

| [`app_maker`](_autosummary/py2api.py2rest.app_maker.html.md#module-py2api.py2rest.app_maker)     | Build a Flask app that serves a py2api object wrapper over HTTP.                                                                |
|------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------|
| [`constants`](_autosummary/py2api.py2rest.constants.html.md#module-py2api.py2rest.constants)     | Constant names used by the py2api REST layer.                                                                                   |
| [`input_trans`](_autosummary/py2api.py2rest.input_trans.html.md#module-py2api.py2rest.input_trans) | Input transformation for the REST layer: parse request arguments into the Python call arguments expected by the wrapped object. |
| [`obj_wrap`](_autosummary/py2api.py2rest.obj_wrap.html.md#module-py2api.py2rest.obj_wrap)       | Web-facing object wrapper (adds LRU caching) for the REST layer.                                                                |
| [`rest2py`](_autosummary/py2api.py2rest.rest2py.html.md#module-py2api.py2rest.rest2py)         | Client helpers to call a py2api REST service from Python.                                                                       |


# _autosummary/py2api.py2rest.app_maker.html.md

# py2api.py2rest.app_maker

Build a Flask app that serves a py2api object wrapper over HTTP.

### Functions

| `add_routes_to_app`(app, routes)               |    |
|------------------------------------------------|----|
| `dflt_run_app_kwargs`()                        |    |
| `dispatch_funcs_to_web_app`(funcs[, ...])      |    |
| `mk_app`(app_name[, routes, app_config, cors]) |    |
| `route_wrapper`(route_ow[, route_name])        |    |

### Classes

| `Struct`(\*\*attrs)   |    |
|-----------------------|----|

### Exceptions

| [`ClientError`](_autosummary/py2api.py2rest.app_maker.html.md#py2api.py2rest.app_maker.ClientError)(message[, status_code, payload])   |    |
|-------------------------------------------------------------------------------------------------|----|

### *exception* py2api.py2rest.app_maker.ClientError(message, status_code=None, payload=None)

Bases: [`Exception`](https://docs.python.org/3/builtins/exceptions.html#Exception)


# _autosummary/py2api.py2rest.constants.html.md

# py2api.py2rest.constants

Constant names used by the py2api REST layer.


# _autosummary/py2api.py2rest.input_trans.html.md

# py2api.py2rest.input_trans

Input transformation for the REST layer: parse request arguments into the
Python call arguments expected by the wrapped object.

### Functions

| `get_request_data_from_source`(request, source)   |    |
|---------------------------------------------------|----|

### Classes

| [`InputTrans`](_autosummary/py2api.py2rest.input_trans.html.md#py2api.py2rest.input_trans.InputTrans)([trans_spec, dflt_spec, sources])   | InputTrans allows to flexibly define a callable object to convert arguments into the types expected by the attribute that will be called.   |
|-------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------|
| [`InputTransWithAttrInURL`](_autosummary/py2api.py2rest.input_trans.html.md#py2api.py2rest.input_trans.InputTransWithAttrInURL)([trans_spec, ...])     | Version of (py2rest) InputTrans that gets its attr from the url itself.                                                                     |

### *class* py2api.py2rest.input_trans.InputTrans(trans_spec=None, dflt_spec=None, sources=('_json', '_args', '_route'))

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

InputTrans allows to flexibly define a callable object to convert arguments into the types expected by the
attribute that will be called.

The objective is to transform a flask request into a dict that contains arguments that can be understood by the
function or method the attribute points to. Therefore it does two things:
(1) Collect argument names and values from the request object
(2) Transform/convert/cast the argument values to values the function or method expects
(3) Adding arguments that haven’t been specified, along with default values

Everything is defined by a trans_spec parameter, which is either

> * a callable (converter function that will be applied to an argument value), or
> * a dict with one or more of the following fields:
>   : ‘_source’: {source: trans_spec, …} dict,
>     ‘_attr’: {attr: trans_spec} dict
>     ‘_argname’: {argname: trans_spec, …} dict,
>     ‘_else’: trans_spec

See that this specification language is defined recursively since every trans_spec mentioned above could be itself
a callable or a trans_spec dict.

The way it works is that when we ask for the {arg: val, …} data for a given (attr, request) pair, for each
(source, attr, argname, val) tuple extracted from request (where source denotes where the data was extracted (e.g.
from request.args or request.json)), we look for a match in a depth-first search in the trans_spec, in the order
specified above. That is:

> * We first look to see if there’s any particular instructions for the source in question, if we find nothing…
> * we see if the attr is mentioned in the \_attr keys, and if we find nothing…
> * we see if the argument name is mentioned in the \_argname keys, and if we find nothing…
> * we see if the type of val is mentioned in the \_valtype keys (using isinstance(val, valtype), and if not…
> * if there’s an else, we look in there, and if there was no else, or still didn’t find anything
> * we don’t convert the argument’s value at all.

By “find nothing”, we mean “find a callable”.

Note that you only need to specify those cases that need special treatment. For example, if your attr (function)
expects a string argument, and your request represents this argument as a string (which is always the case if
it’s in the url), then there is no need to mention that argument at all.

Further, if you use the same argument name and type to represent the same “thing”, no matter what the attribute
(which, by the way, is good practice), then you only need to specify an \_argname: trans_func once (unless the
type of the argument will be different according to the source (e.g. url query (args) or json payload).

Other important note: The top level \_valtype and \_else were included for consistency and completeness,
but rare are the cases that they’d actually be included in the specification, and if used, should be used with care.
An \_else at the top level will result in all arguments that were not resolved by \_attr, \_argname, or \_valtype, to be
cast to the same single type.
Similarly, a \_valtype at the top level will result in all arguments that were not resolved by \_attr or \_argname to
be cast a type that is only conditioned by the VALTYPE of the argument.

Additionally, the class provides two other parameters:

> * dflt_spec: A {attr: {argname: val, …}, …} dict that allows us to overwrite the functions defaults, or
>   : include defaults that are not even in the function.
> * sources: A tuple of sources that InputTrans should extract from the request, and in which order. This is
>   : might be used to force only specific sources to be used, or which sources should have the priority.
>     : For priority, the last source mentioned has priority. That is, if sources=(‘_json’, ‘_args’), which is the
>       default, this means that if an argument is mentioned both in request.json and request.args, it is the
>       one in request.args that will be taken.
```pycon
>>> from urllib.parse import parse_qsl, urlsplit
>>> class MockRequest(object):  # a class to mockup a web service request
...     def __init__(self, url=None, json=None):
...         self.url = url
...         self.json = json or {}
...     @property
...     def args(self):
...         if self.url is not None:
...             return dict(parse_qsl(urlsplit(self.url).query))
...         else:
...             return dict()
>>> # Most of the time, all you'll need is to specify the argnames that need to be converted, plus what ever
>>> # exceptions to this you might have (usually, if the conversion depends on the attribute name).
>>> trans_spec = {
...     _ARGNAME: {
...         'g': float,  # all g should be converted to float (unless... see _ATTR specification)
...         'pi': lambda x: int(float(x)),  # all pi arguments should be converted to int
...     },
...     _ATTR: {
...         'special_attr': {
...             _ARGNAME: {
...                 'g': list,  # if g is an argument of the special_attr function, it should be converted to list
...                 'e': set,  # e argument of special_attr function should be converted to a set
...             }
...         }
...     },  # And that's all. All other arguments should be left alone.
... }
>>> input_trans = InputTrans(trans_spec)
>>> url = '?attr=any_attr&g=1.61&e=2.17&pi=3.14&x=something_else'
>>>
>>> expected = ('any_attr', {'g': 1.61, 'e': '2.17', 'pi': 3, 'x': 'something_else'})
>>> assert input_trans(request=MockRequest(url)) == expected
>>> # ('any_attr', {'g': 1.61, 'e': '2.17', 'pi': 3, 'x': 'something_else'})
>>>
>>> request = MockRequest(url='?attr=special_attr&g=1.61&e=2.17&pi=3.14')
>>> expected = ('special_attr', {'g': ['1', '.', '6', '1'], 'e': {'1', '7', '.', '2'}, 'pi': 3})
>>> assert input_trans(request) == expected
>>> #('special_attr', {'g': ['1', '.', '6', '1'], 'e': {'7', '2', '1', '.'}, 'pi': 3})
>>>
>>> ####### And now, a more complicated example #############
>>> # The following more complicated example demonstrates how one can
>>> #   * condition the conversion on the source (whether it's from request.args (url query) or request.json)
>>> #   * condition the conversion on the val type, nested within another condition, or not
>>> from pprint import pprint
>>>
>>> def test_item(input_trans, request):
...     attr, kwargs = input_trans(request)
...     print("Testing with {}".format(attr))
...     return kwargs
...
>>> trans_spec = {
...     _ATTR: {
...         'special_attr': {
...             _ARGNAME: {
...                 'list_1': str,
...                 'list_2': lambda x: '|'.join(x),
...                 'float_1': lambda x: int(float(x))
...             }
...         }
...     },
...     _ARGNAME: {
...         'list_1': set,
...         'list_2': {
...             _SOURCE: {
...                 _ARGS: lambda x: tuple(x.split('|'))
...             },
...             _ELSE: tuple
...         },
...         'int_1': int,
...         'float_1': float
...     }
... }
>>> input_trans = InputTrans(trans_spec=trans_spec)
>>> request = MockRequest(
...     json={
...         'list_1': ['should', 'become', 'set'],
...         'list_2': ['should', 'become', 'tuple']
...     }
... )
>>> request.url = '?attr=special_attr&int_1=34&float_1=3.14159'
>>> got = test_item(input_trans, request=request)
Testing with special_attr
>>> expected = {'list_1': "['should', 'become', 'set']",
...     'list_2': 'should|become|tuple',
...     'int_1': 34, 'float_1': 3}
>>> assert got == expected
>>>
>>> request.url = '?attr=any_attr&int_1=34&float_1=3.14159'
>>> got = test_item(input_trans, request=request)
Testing with any_attr
>>> expected = {'list_1': {'should', 'become', 'set'},
...     'list_2': ('should', 'become', 'tuple'),
...     'int_1': 34, 'float_1': 3.14159}
>>> assert got == expected
>>>
>>> request = MockRequest(
...     url='?attr=any_attr&float_1=3.14159&list_2=should|become|tuple',
...     json={
...         'list_1': ['should', 'become', 'set'],
...         'other_arg': 'another arg'
...     }
... )
>>>
>>> got = test_item(input_trans, request=request)
Testing with any_attr
>>> expected = {'list_1': {'set', 'should', 'become'},
...         'other_arg': 'another arg',
...         'float_1': 3.14159,
...         'list_2': ('should', 'become', 'tuple')}
>>> assert got == expected
>>>
>>> request = MockRequest(
...     url='?attr=any_attr&int_1=34&float_1=2.71',
...     json={
...         'list_1': ['should', 'become', 'set'],
...         'list_2': ['should', 'become', 'tuple'],
...         'other_arg': 'another arg',
...         'float_1': 3.14159
...     }
... )
>>> got = test_item(input_trans, request=request)
Testing with any_attr
>>> expected = {'list_1': {'should', 'set', 'become'},
...         'list_2': ('should', 'become', 'tuple'),
...         'other_arg': 'another arg',
...         'float_1': 2.71, 'int_1': 34}
>>> assert got == expected
```

### *class* py2api.py2rest.input_trans.InputTransWithAttrInURL(trans_spec=None, dflt_spec=None, sources=('_json', '_args', '_route'), attr_from_url='(\\\\w+)$')

Bases: [`InputTrans`](_autosummary/py2api.py2rest.input_trans.html.md#py2api.py2rest.input_trans.InputTrans)

Version of (py2rest) InputTrans that gets its attr from the url itself.


# _autosummary/py2api.py2rest.obj_wrap.html.md

# py2api.py2rest.obj_wrap

Web-facing object wrapper (adds LRU caching) for the REST layer.

### Classes

| `WebObjWrapper`([obj_constructor, ...])   |    |
|-------------------------------------------|----|


# _autosummary/py2api.py2rest.rest2py.html.md

# py2api.py2rest.rest2py

Client helpers to call a py2api REST service from Python.

### Classes

| `API`([root_url, route_root])             |    |
|-------------------------------------------|----|
| `Rest2Py`(root_url, py2rest[, attr_list]) |    |


# _autosummary/py2api.scrap_obj_wrap.html.md

# py2api.scrap_obj_wrap

Base module to wrap a “controller” class for a web service REST API.

This module is stripped to its minimal (but still powerful) functionality,
containing only two imports from the
Python’s (2.7) standard library: re and json, and includes all necessary code
in this single .py file.

Many useful utils to extend its functionality are included elsewhere so as to
enable the deployment of minimum-necessary code, crucial, for instance,
for micro-services.

### Classes

| `ObjWrap`(obj_constructor[, ...])   |    |
|-------------------------------------|----|


# _autosummary/py2api.util.html.md

# py2api.util

Utilities for py2api: attribute-permission filters, docstring enhancement,
and output-to-JSON conversion helpers used by the object wrappers.

### Functions

| `argname_based_specs_from`(specs)                                                            |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
|----------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `default_to_jdict`(result[, result_field])                                                   |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| [`enhanced_docstr`](_autosummary/py2api.util.html.md#py2api.util.enhanced_docstr)(func)                       | Returns the string of func._\_doc_\_ where it prepended the function call description (i.e. function name, arguments, and default values).                                                                                                                                                                                                                                                                                                                                                                                  |
| `get_attr_recursively`(obj, attr[, default])                                                 |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| [`get_pattern_from_attr_permissions_dict`](_autosummary/py2api.util.html.md#py2api.util.get_pattern_from_attr_permissions_dict)(...) | Construct a compiled regular expression from a permissions dict containing a list of what to include and exclude. Will be used in ObjWrapper if permissible_attr_pattern is a dict. Note that the function enforces certain patterns (like inclusions ending with $ unless they end with <br/><br/>```<br/>*<br/>```<br/><br/>, etc. What is not checked for is that the "." was meant, or if it was "." that was meant. This shouldn't be a problem in most cases, and hey! It's to the user to know regular expressions!. |
| `obj_str_from_obj`(obj)                                                                      |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |

### Classes

| `PermissibleAttr`([permissible_attrs])   |    |
|------------------------------------------|----|

### py2api.util.enhanced_docstr(func)

Returns the string of func._\_doc_\_ where it prepended the function call description
(i.e. function name, arguments, and default values).

* **Parameters:**
  **func**
* **Returns:**

```pycon
>>> def some_function(x):
...     pass
...
>>> class SomeClass(object):
...     pass
...
>>> def foo(a, b=3, c='as', d=SomeClass, dd=some_function, ddd=None, *args, **kwargs):
...     '''some documentation...'''
...     pass
>>> print(enhanced_docstr(foo))
foo(a, b=3, c="as", d=SomeClass, dd=some_function, ddd=None, *args, **kwargs)
some documentation...
```

A function with no default arguments keeps all of its positional args
(regression: `args[:-len(dflts)]` used to drop them all when `dflts` was empty):

```pycon
>>> def no_defaults(a, b, c):
...     '''some docs'''
>>> print(enhanced_docstr(no_defaults))
no_defaults(a, b, c)
some docs
```

### py2api.util.get_pattern_from_attr_permissions_dict(attr_permissions)

Construct a compiled regular expression from a permissions dict containing a list of what to include and exclude.
Will be used in ObjWrapper if permissible_attr_pattern is a dict.
Note that the function enforces certain patterns (like inclusions ending with $ unless they end with 

```
*
```

, etc.
What is not checked for is that the “.” was meant, or if it was “.” that was meant.
This shouldn’t be a problem in most cases, and hey! It’s to the user to know regular expressions!

* **Parameters:**
  **attr_permissions** – A dict of the format {‘include’: INCLUSION_LIST, ‘exclude’: EXCLUSION_LIST}.
  Both ‘include’ and ‘exclude’ are optional, and their lists can be empty.
* **Returns:**
  a re.compile object

```pycon
>>> attr_permissions = {
...     'include': ['i.want.this', 'he.wants.that'],
...     'exclude': ['i.want', 'he.wants', 'and.definitely.not.this']
... }
>>> r = get_pattern_from_attr_permissions_dict(attr_permissions)
>>> test = ['i.want.this', 'i.want.this.too', 'he.wants.that', 'he.wants.that.other.thing',
...         'i.want.ice.cream', 'he.wants.me'
...        ]
>>> for t in test:
...     print("{}: {}".format(t, bool(r.match(t))))
i.want.this: True
i.want.this.too: False
he.wants.that: True
he.wants.that.other.thing: False
i.want.ice.cream: False
he.wants.me: False
```


# about-this-build.html.md

# About this build

This documentation was built on **2026-12-23 21:08 UTC** from commit e6530c8 on branch master, for **py2api 0.0.6** (from pyproject.toml).

#### WARNING
The documentation and the package may be misaligned:

- The documented version (0.0.6) is behind the latest release on PyPI (0.0.7): `pip install py2api` gives newer code than these docs describe.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | e6530c8305f8a6cabd3678ae8ba7ac9bcf9574ad |
| Branch              | master                                   |
| Tags at this commit | none                                     |
| Working tree        | clean                                    |
| Remote              | https://github.com/thorwhalen/py2api     |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | thorwhalen/py2api                                                             |
| Run          | 51438139454                                                                   |
| Ref          | refs/heads/master                                                             |
| Event commit | e6530c8305f8a6cabd3678ae8ba7ac9bcf9574ad (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.32  |
| Sphinx   | 9.1.1   |
| docutils | 0.22.4  |
| Python   | 3.12.16 |

## Configuration as resolved

|               |                                         |
|---------------|-----------------------------------------|
| theme         | auto (Sphinx theme sphinxawesome_theme) |
| accent        | #006e4b                                 |
| api_generator | autosummary                             |
| ignore        | tests/, scrap/, examples/               |
| agent_outputs | true                                    |
| aggregates    | md                                      |
| ai_artifacts  | true                                    |

## Package on PyPI

Latest release: 0.0.7, newer than the documented version (0.0.6).

## Reproduce

```bash
git clone https://github.com/thorwhalen/py2api && cd py2api
git checkout e6530c8305f8a6cabd3678ae8ba7ac9bcf9574ad
pip install "epythet==0.2.32"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).


