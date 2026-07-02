/**
 * Licensed to the Apache Software Foundation (ASF) under one
 * or more contributor license agreements.  See the NOTICE file
 * distributed with this work for additional information
 * regarding copyright ownership.  The ASF licenses this file
 * to you under the Apache License, Version 2.0 (the
 * "License"); you may not use this file except in compliance
 * with the License.  You may obtain a copy of the License at
 *
 *   http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing,
 * software distributed under the License is distributed on an
 * "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
 * KIND, either express or implied.  See the License for the
 * specific language governing permissions and limitations
 * under the License.
 */
import { t } from '@apache-superset/core/translation';
import { SupersetClient } from '@superset-ui/core';
import rison from 'rison';
import { createErrorHandler } from './utils';

interface DeleteCallbacks {
  addSuccessToast: (msg: string) => void;
  addDangerToast: (msg: string) => void;
  refreshData: () => void;
}

/**
 * Deletes a single resource via the REST API.
 *
 * @param resource - API resource name (e.g. ``'css_template'``, ``'annotation_layer'``)
 * @param id - primary key of the resource to delete
 * @param displayName - human-readable name shown in toast messages
 * @param callbacks - ``addSuccessToast``, ``addDangerToast``, ``refreshData``
 * @param onSuccess - optional extra callback invoked after a successful delete
 */
export function handleResourceDelete(
  resource: string,
  id: number,
  displayName: string,
  callbacks: DeleteCallbacks,
  onSuccess?: () => void,
): Promise<void> {
  const { addSuccessToast, addDangerToast, refreshData } = callbacks;
  return SupersetClient.delete({
    endpoint: `/api/v1/${resource}/${id}`,
  }).then(
    () => {
      refreshData();
      addSuccessToast(t('Deleted: %s', displayName));
      onSuccess?.();
    },
    createErrorHandler(errMsg =>
      addDangerToast(
        t('There was an issue deleting %s: %s', displayName, errMsg),
      ),
    ),
  );
}

/**
 * Deletes multiple resources via the REST API bulk-delete endpoint.
 *
 * @param resource - API resource name
 * @param items - array of objects with at least an ``id`` field
 * @param callbacks - ``addSuccessToast``, ``addDangerToast``, ``refreshData``
 * @param resourceLabel - optional label for the error toast (e.g. ``'templates'``)
 */
export function handleBulkResourceDelete(
  resource: string,
  items: { id: number }[],
  callbacks: DeleteCallbacks,
  resourceLabel?: string,
): Promise<void> {
  const { addSuccessToast, addDangerToast, refreshData } = callbacks;
  const label = resourceLabel ?? resource;
  return SupersetClient.delete({
    endpoint: `/api/v1/${resource}/?q=${rison.encode(items.map(({ id }) => id))}`,
  }).then(
    ({ json = {} }: { json?: Record<string, string> }) => {
      refreshData();
      addSuccessToast(json.message ?? t('Deleted'));
    },
    createErrorHandler(errMsg =>
      addDangerToast(
        t('There was an issue deleting the selected %s: %s', label, errMsg),
      ),
    ),
  );
}
