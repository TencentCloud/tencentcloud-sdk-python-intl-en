# -*- coding: utf8 -*-
# Copyright (c) 2017-2025 Tencent. All Rights Reserved.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#    http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.


# CAM signature/authentication error.
AUTHFAILURE = 'AuthFailure'

# AuthFailure.HeaderInvalid
AUTHFAILURE_HEADERINVALID = 'AuthFailure.HeaderInvalid'

# AuthFailure.JwtTokenInvalid
AUTHFAILURE_JWTTOKENINVALID = 'AuthFailure.JwtTokenInvalid'

# Operation failed.
FAILEDOPERATION = 'FailedOperation'

# Failed to call the <apiName> API of the <serviceName> service: <message>.
FAILEDOPERATION_CALLTHIRDPARTAPIERROR = 'FailedOperation.CallThirdPartApiError'

# CommonUnknown
FAILEDOPERATION_COMMONUNKNOWN = 'FailedOperation.CommonUnknown'

# Failed to create the workflow.
FAILEDOPERATION_CREATEWORKFLOWFAILED = 'FailedOperation.CreateWorkflowFailed'

# The dimension has dependent metrics and cannot be deleted.
FAILEDOPERATION_DIMENSIONDEPENDENCYERROR = 'FailedOperation.DimensionDependencyError'

# The dimension is referenced by an entity and cannot be deleted.
FAILEDOPERATION_DIMENSIONINUSEBYENTITY = 'FailedOperation.DimensionInUseByEntity'

# The dimension does not exist.
FAILEDOPERATION_DIMENSIONNOTFOUND = 'FailedOperation.DimensionNotFound'

# This data source connection is already associated with an analytical catalog. Only one analytical catalog can be created per connection in the same workspace.
FAILEDOPERATION_DUPLICATEANACATALOG = 'FailedOperation.DuplicateAnaCatalog'

# The default data catalog ({0}) for this data source already exists.
FAILEDOPERATION_DUPLICATEDEFAULTANACATALOG = 'FailedOperation.DuplicateDefaultAnaCatalog'

# Active workflow runs exist. The operation cannot be performed.
FAILEDOPERATION_EXISTWORKFLOWEXECUTIONS = 'FailedOperation.ExistWorkflowExecutions'

# The number of tags has reached the maximum allowed limit.
FAILEDOPERATION_LABELCOUNTLIMIT = 'FailedOperation.LabelCountLimit'

# The tag name already exists. A tag with the same name already exists in the workspace.
FAILEDOPERATION_LABELNAMEDUPLICATE = 'FailedOperation.LabelNameDuplicate'

# The metric is referenced by an entity and cannot be deleted.
FAILEDOPERATION_METRICINUSEBYENTITYDELETE = 'FailedOperation.MetricInUseByEntityDelete'

# mlflow failed.
FAILEDOPERATION_MLFLOWFAILEDOPERATION = 'FailedOperation.MlflowFailedOperation'

# No workflow runs require operation.
FAILEDOPERATION_NOWORKFLOWEXECUTIONNEEDOPERATE = 'FailedOperation.NoWorkflowExecutionNeedOperate'

# Failed to rerun the workflow
FAILEDOPERATION_RERUNWORKFLOWFAIL = 'FailedOperation.RerunWorkflowFail'

# Failed to run workflow
FAILEDOPERATION_RUNWORKFLOWFAIL = 'FailedOperation.RunWorkflowFail'

# The execution ID returned by running the workflow is empty.
FAILEDOPERATION_RUNWORKFLOWFAILEXECUTIONIDEMPTY = 'FailedOperation.RunWorkflowFailExecutionIdEmpty'

# Published models cannot be deleted. Take the model offline first.
FAILEDOPERATION_SEMANTICMODELPUBLISHEDCANNOTDELETE = 'FailedOperation.SemanticModelPublishedCannotDelete'

# Internal service error.
FAILEDOPERATION_SERVICEERROR = 'FailedOperation.ServiceError'

# Tencent Cloud SDK request error.
FAILEDOPERATION_TENCENTCLOUDSDKERROR = 'FailedOperation.TencentCloudSDKError'

# Failed to update the workflow.
FAILEDOPERATION_UPDATEWORKFLOWFAILED = 'FailedOperation.UpdateWorkflowFailed'

# This workflow is deployed through a bundle package. Do not edit it.
FAILEDOPERATION_WORKFLOWBUNDLENOPERMISSION = 'FailedOperation.WorkflowBundleNoPermission'

# The number of workflows exceeds the upper limit of 10,000.
FAILEDOPERATION_WORKFLOWCOUNTLIMIT = 'FailedOperation.WorkflowCountLimit'

# Failed to acquire the distributed lock for the workflow name.
FAILEDOPERATION_WORKFLOWCREATELOCKACQUIREFAILED = 'FailedOperation.WorkflowCreateLockAcquireFailed'

# The workflow run record has been deleted.
FAILEDOPERATION_WORKFLOWEXECUTIONHASBEENDELETED = 'FailedOperation.WorkflowExecutionHasBeenDeleted'

# No operation permissions.
FAILEDOPERATION_WORKFLOWNOPERMISSION = 'FailedOperation.WorkflowNoPermission'

# YamlConfigDeleteFailed
FAILEDOPERATION_YAMLCONFIGDELETEFAILED = 'FailedOperation.YamlConfigDeleteFailed'

# Internal error.
INTERNALERROR = 'InternalError'

# Business logic error.
INTERNALERROR_BIZEXCEPTION = 'InternalError.BizException'

# The operation failed.
INTERNALERROR_FAILEDOPERATION = 'InternalError.FailedOperation'

# The API is busy. Try again later.
INTERNALERROR_INTERFACECALLERROR = 'InternalError.InterfaceCallError'

# Invalid parameter.
INTERNALERROR_INVALIDPARAMETER = 'InternalError.InvalidParameter'

# mlflow error.
INTERNALERROR_MLFLOWINTERNALERROR = 'InternalError.MlflowInternalError'

# The mlflow service does not exist.
INTERNALERROR_MLFLOWSERVERNOTFOUND = 'InternalError.MlflowServerNotFound'

# The current account does not have permission to operate this resource: it is not in the workspace, or the account lacks view/run/delete permissions for this resource.
INTERNALERROR_PERMISSIONDENIED = 'InternalError.PermissionDenied'

# The resource does not exist or is not visible: the ID does not exist, does not belong to the current workspace, or has been deleted. If TaskRunId is a non-execution-layer JobId (such as the scheduling instance WorkflowTaskRunId), the JobNotFound subcode is returned.
INTERNALERROR_RESOURCENOTFOUND = 'InternalError.ResourceNotFound'

# Unknown error.
INTERNALERROR_UNKNOWNERROR = 'InternalError.UnknownError'

# Parameter error.
INVALIDPARAMETER = 'InvalidParameter'

# CommonInvalidArgument
INVALIDPARAMETER_COMMONINVALIDARGUMENT = 'InvalidParameter.CommonInvalidArgument'

# DimensionNotFound
INVALIDPARAMETER_DIMENSIONNOTFOUND = 'InvalidParameter.DimensionNotFound'

# Invalid experiment type.
INVALIDPARAMETER_EXPERIMENTTYPEINVALID = 'InvalidParameter.ExperimentTypeInvalid'

# Invalid parameter.
INVALIDPARAMETER_INVALIDPARAMETER = 'InvalidParameter.InvalidParameter'

# Invalid parameter.
INVALIDPARAMETER_INVALIDPARAMSERROR = 'InvalidParameter.InvalidParamsError'

# JWT authentication failed.
INVALIDPARAMETER_JWTAUTHFAILURE = 'InvalidParameter.JWTAuthFailure'

# MetricInvalidStatus
INVALIDPARAMETER_METRICINVALIDSTATUS = 'InvalidParameter.MetricInvalidStatus'

# MetricNotFound
INVALIDPARAMETER_METRICNOTFOUND = 'InvalidParameter.MetricNotFound'

# SemanticModelNotFound
INVALIDPARAMETER_SEMANTICMODELNOTFOUND = 'InvalidParameter.SemanticModelNotFound'

# The user does not exist.
INVALIDPARAMETER_UGRUSERNOTEXIST = 'InvalidParameter.UGRUserNotExist'

# Parameter value error.
INVALIDPARAMETERVALUE = 'InvalidParameterValue'

# Duplicate task names exist in the same workflow.
INVALIDPARAMETERVALUE_DUPLICATETASKNAMEERROR = 'InvalidParameterValue.DuplicateTaskNameError'

# The FieldToRemove deletion path is invalid, or it does not match any deletable field (no-op).
INVALIDPARAMETERVALUE_FIELDTOREMOVEPATHINVALID = 'InvalidParameterValue.FieldToRemovePathInvalid'

# The user group ID list cannot be empty.
INVALIDPARAMETERVALUE_GROUPIDSEMPTY = 'InvalidParameterValue.GroupIdsEmpty'

# The user group Id does not exist.
INVALIDPARAMETERVALUE_GROUPNOTEXIST = 'InvalidParameterValue.GroupNotExist'

# Invalid user group ID.
INVALIDPARAMETERVALUE_INVALIDGROUPID = 'InvalidParameterValue.InvalidGroupId'

# Invalid tag ID.
INVALIDPARAMETERVALUE_INVALIDLABELID = 'InvalidParameterValue.InvalidLabelId'

# Parameter error.
INVALIDPARAMETERVALUE_INVALIDPARAMETER = 'InvalidParameterValue.InvalidParameter'

# Invalid tag ID format or value.
INVALIDPARAMETERVALUE_INVALIDTAGID = 'InvalidParameterValue.InvalidTagId'

# Invalid tag value ID format or value.
INVALIDPARAMETERVALUE_INVALIDTAGVALUEID = 'InvalidParameterValue.InvalidTagValueId'

# Invalid Key value in the workflow list filter field.
INVALIDPARAMETERVALUE_LISTWORKFLOWFILTERPARAMERROR = 'InvalidParameterValue.ListWorkflowFilterParamError'

# The number of elements in LoopDataArray exceeds the maximum allowed value.
INVALIDPARAMETERVALUE_LOOPDATAARRAYELEMENTCOUNTLIMIT = 'InvalidParameterValue.LoopDataArrayElementCountLimit'

# The LoopDataArray value is neither a JSON array literal nor a {{var}} placeholder expression.
INVALIDPARAMETERVALUE_LOOPDATAARRAYJSONINVALID = 'InvalidParameterValue.LoopDataArrayJsonInvalid'

# LoopDataArray value parsed successfully, but the top-level node is not a JSON array.
INVALIDPARAMETERVALUE_LOOPDATAARRAYNOTJSONARRAY = 'InvalidParameterValue.LoopDataArrayNotJsonArray'

# The LoopDataArray value is neither a JSON array literal nor a {{var}} placeholder expression.
INVALIDPARAMETERVALUE_LOOPDATAARRAYNOTJSONARRAYLITERAL = 'InvalidParameterValue.LoopDataArrayNotJsonArrayLiteral'

# The LoopDataArray field of the FOR_EACH task is empty or contains only whitespace characters.
INVALIDPARAMETERVALUE_LOOPDATAARRAYVALUEBLANK = 'InvalidParameterValue.LoopDataArrayValueBlank'

# The string length of the LoopDataArray field in the FOR_EACH task exceeds the maximum allowed value.
INVALIDPARAMETERVALUE_LOOPDATAARRAYVALUELENGTHLIMIT = 'InvalidParameterValue.LoopDataArrayValueLengthLimit'

# The LoopDataArray variable expression does not conform to placeholder syntax. Braces must be paired and not nested.
INVALIDPARAMETERVALUE_LOOPDATAARRAYVARIABLEEXPRESSIONINVALID = 'InvalidParameterValue.LoopDataArrayVariableExpressionInvalid'

# Parameter <parameter> cannot be empty.
INVALIDPARAMETERVALUE_PARAMBLANKERROR = 'InvalidParameterValue.ParamBlankError'

# None of the parameters in the parameter group are passed in.
INVALIDPARAMETERVALUE_PARAMGROUPMISSINGERROR = 'InvalidParameterValue.ParamGroupMissingError'

# Parameter <parameter> does not meet the requirement: <message>
INVALIDPARAMETERVALUE_PARAMILLEGALERROR = 'InvalidParameterValue.ParamIllegalError'

# Parameter <parameter> cannot be null.
INVALIDPARAMETERVALUE_PARAMNULLERROR = 'InvalidParameterValue.ParamNullError'

# 
INVALIDPARAMETERVALUE_SCHEDULEDTIMECONFIGPREVIEWOVERFLOW = 'InvalidParameterValue.ScheduledTimeConfigPreviewOverflow'

# The specified tag does not exist.
INVALIDPARAMETERVALUE_TAGNOTEXIST = 'InvalidParameterValue.TagNotExist'

# The specified tag value does not exist.
INVALIDPARAMETERVALUE_TAGVALUENOTEXIST = 'InvalidParameterValue.TagValueNotExist'

# The task is configured with GPU resource extension properties, but the current resource group is not of the GPU compute type.
INVALIDPARAMETERVALUE_TASKGPUCOMPUTETYPEREQUIREDERROR = 'InvalidParameterValue.TaskGpuComputeTypeRequiredError'

# The task Source must be 2 (Git) or 5 (workspace).
INVALIDPARAMETERVALUE_TASKHOOKSOURCEINVALID = 'InvalidParameterValue.TaskHookSourceInvalid'

# The referenced object does not exist or has been deleted.
INVALIDPARAMETERVALUE_TASKHOOKVALIDATIONFAILED = 'InvalidParameterValue.TaskHookValidationFailed'

# The task name contains invalid characters.
INVALIDPARAMETERVALUE_TASKNAMECONTAINSILLEGALCHARACTERSERROR = 'InvalidParameterValue.TaskNameContainsIllegalCharactersError'

# The task name exceeds the 128-character limit.
INVALIDPARAMETERVALUE_TASKNAMEEXCEEDSLIMITERROR = 'InvalidParameterValue.TaskNameExceedsLimitError'

# Remove the resource group configuration for this task type.
INVALIDPARAMETERVALUE_TASKTYPENOTSUPPORTRESOURCEGROUP = 'InvalidParameterValue.TaskTypeNotSupportResourceGroup'

# The task type property name is not registered in the system.
INVALIDPARAMETERVALUE_TASKTYPEPROPERTYKEYERROR = 'InvalidParameterValue.TaskTypePropertyKeyError'

# The task type attribute value is required in the input parameters, but it was not passed.
INVALIDPARAMETERVALUE_TASKTYPEPROPERTYKEYVALUEREQUESTREQUIREDERROR = 'InvalidParameterValue.TaskTypePropertyKeyValueRequestRequiredError'

# Conflicting mutually exclusive properties are passed in the task type extension properties. Do not pass mutually exclusive properties at the same time.
INVALIDPARAMETERVALUE_TASKTYPEPROPERTYMUTUALLYEXCLUSIVEERROR = 'InvalidParameterValue.TaskTypePropertyMutuallyExclusiveError'

# The user Uin list cannot be empty.
INVALIDPARAMETERVALUE_USERUINSEMPTY = 'InvalidParameterValue.UserUinsEmpty'

# Workflow scheduling cron expression configuration error: The cron expression syntax or logic is invalid.
INVALIDPARAMETERVALUE_WORKFLOWCRONEXPRESSIONERROR = 'InvalidParameterValue.WorkflowCronExpressionError'

# The end time cannot be earlier than the start time.
INVALIDPARAMETERVALUE_WORKFLOWENDTIMELESSSTARTTIME = 'InvalidParameterValue.WorkflowEndTimeLessStartTime'

# Duplicate workflow name.
INVALIDPARAMETERVALUE_WORKFLOWNAMEEXISTS = 'InvalidParameterValue.WorkflowNameExists'

# Invalid workflow name.
INVALIDPARAMETERVALUE_WORKFLOWNAMEINVALID = 'InvalidParameterValue.WorkflowNameInvalid'

# The query time range exceeds the 60-day limit.
INVALIDPARAMETERVALUE_WORKFLOWQUERYENDTIMEANDSTARTTIMEEXCEED = 'InvalidParameterValue.WorkflowQueryEndTimeAndStartTimeExceed'

# The workflow scheduling start time cannot be later than the end time.
INVALIDPARAMETERVALUE_WORKFLOWSTARTTIMEAFTERENDTIMEERROR = 'InvalidParameterValue.WorkflowStartTimeAfterEndTimeError'

# Check the advanced workflow trigger configuration and correct the invalid JSON content.
INVALIDPARAMETERVALUE_WORKFLOWTRIGGERADVANCEDCONFIGERROR = 'InvalidParameterValue.WorkflowTriggerAdvancedConfigError'

# YamlConfigInvalidFormat
INVALIDPARAMETERVALUE_YAMLCONFIGINVALIDFORMAT = 'InvalidParameterValue.YamlConfigInvalidFormat'

# The maximum number of custom roles has been reached.
LIMITEXCEEDED_CUSTOMROLEQUOTA = 'LimitExceeded.CustomRoleQuota'

# The number of Setats catalogs for the current tenant has reached the upper limit (maximum 5).
LIMITEXCEEDED_SETATSCATALOGLIMITEXCEEDED = 'LimitExceeded.SetatsCatalogLimitExceeded'

# The number of user group members exceeds the workspace limit.
LIMITEXCEEDED_WORKSPACEGROUPMEMBERQUOTA = 'LimitExceeded.WorkspaceGroupMemberQuota'

# The maximum number of user groups in the workspace has been reached.
LIMITEXCEEDED_WORKSPACEGROUPQUOTA = 'LimitExceeded.WorkspaceGroupQuota'

# The maximum number of users in the workspace has been reached.
LIMITEXCEEDED_WORKSPACEUSERQUOTA = 'LimitExceeded.WorkspaceUserQuota'

# Missing parameter error.
MISSINGPARAMETER = 'MissingParameter'

# MetricViewConfigNotFound
MISSINGPARAMETER_METRICVIEWCONFIGNOTFOUND = 'MissingParameter.MetricViewConfigNotFound'

# Missing required parameters.
MISSINGPARAMETER_MISSINGPARAMETER = 'MissingParameter.MissingParameter'

# Operation denied.
OPERATIONDENIED = 'OperationDenied'

# Invalid region.
REGIONERROR = 'RegionError'

# The data catalog already exists.
RESOURCEINUSE_CATALOGALREADYEXISTS = 'ResourceInUse.CatalogAlreadyExists'

# The storage location already exists.
RESOURCEINUSE_LOCATIONALREADYEXISTS = 'ResourceInUse.LocationAlreadyExists'

# The model already exists.
RESOURCEINUSE_MODELALREADYEXISTS = 'ResourceInUse.ModelAlreadyExists'

# The model version already exists.
RESOURCEINUSE_MODELVERSIONALREADYEXISTS = 'ResourceInUse.ModelVersionAlreadyExists'

# The Schema already exists.
RESOURCEINUSE_SCHEMAALREADYEXISTS = 'ResourceInUse.SchemaAlreadyExists'

# The relation model is referenced by an entity relation and cannot be deleted.
RESOURCEINUSE_SEMANTICMODELINUSEBYENTITY = 'ResourceInUse.SemanticModelInUseByEntity'

# The data volume already exists.
RESOURCEINUSE_VOLUMEALREADYEXISTS = 'ResourceInUse.VolumeAlreadyExists'

# Resources do not exist.
RESOURCENOTFOUND = 'ResourceNotFound'

# The specified Catalog does not exist.
RESOURCENOTFOUND_CATALOGNOTFOUND = 'ResourceNotFound.CatalogNotFound'

# The tag does not exist. Check whether the tag ID is correct.
RESOURCENOTFOUND_LABELNOTFOUND = 'ResourceNotFound.LabelNotFound'

# The specified model does not exist.
RESOURCENOTFOUND_MODELNOTFOUND = 'ResourceNotFound.ModelNotFound'

# The specified model version does not exist.
RESOURCENOTFOUND_MODELVERSIONNOTFOUND = 'ResourceNotFound.ModelVersionNotFound'

# Resource does not exist or has been deleted
RESOURCENOTFOUND_ONEFLOWRESOURCENOEXISTERROR = 'ResourceNotFound.OneFlowResourceNoExistError'

# The specified Schema does not exist.
RESOURCENOTFOUND_SCHEMANOTFOUND = 'ResourceNotFound.SchemaNotFound'

# The specified table does not exist.
RESOURCENOTFOUND_TABLENOTFOUND = 'ResourceNotFound.TableNotFound'

# The run does not exist.
RESOURCENOTFOUND_TASKEXECUTIONNOTEXIST = 'ResourceNotFound.TaskExecutionNotExist'

# The specified view does not exist.
RESOURCENOTFOUND_VIEWNOTFOUND = 'ResourceNotFound.ViewNotFound'

# The specified data volume does not exist.
RESOURCENOTFOUND_VOLUMENOTFOUND = 'ResourceNotFound.VolumeNotFound'

# Workflow run does not exist.
RESOURCENOTFOUND_WORKFLOWEXECUTIONNOTEXIST = 'ResourceNotFound.WorkflowExecutionNotExist'

# The workflow does not exist.
RESOURCENOTFOUND_WORKFLOWNOTEXIST = 'ResourceNotFound.WorkflowNotExist'

# No workflow found for the provided workflow ID.
RESOURCENOTFOUND_WORKFLOWNOTFOUND = 'ResourceNotFound.WorkflowNotFound'

# The task in the workflow does not exist.
RESOURCENOTFOUND_WORKFLOWTASKNOTEXIST = 'ResourceNotFound.WorkflowTaskNotExist'

# The scheduling configuration for the workflow was not found.
RESOURCENOTFOUND_WORKFLOWTRIGGERNOTFOUND = 'ResourceNotFound.WorkflowTriggerNotFound'

# Unknown parameter error.
UNKNOWNPARAMETER = 'UnknownParameter'

# System groups cannot be deleted.
UNSUPPORTEDOPERATION_DELETESYSTEMGROUPFAIL = 'UnsupportedOperation.DeleteSystemGroupFail'

# System groups cannot be modified.
UNSUPPORTEDOPERATION_UPDATESYSTEMGROUPFAIL = 'UnsupportedOperation.UpdateSystemGroupFail'

# The workflow run has reached a terminal state and cannot be terminated.
UNSUPPORTEDOPERATION_WORKFLOWEXECUTIONHASREACHEDFINALSTATECANNOTBESTOPPED = 'UnsupportedOperation.WorkflowExecutionHasReachedFinalStateCannotBeStopped'
