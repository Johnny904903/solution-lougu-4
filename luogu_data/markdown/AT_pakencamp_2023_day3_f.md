# AT_pakencamp_2023_day3_f MEX2

- 难度：提高+/省选−（difficulty=4）
- 标签：线段树, 二分, 双指针 two-pointer
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_pakencamp_2023_day3_f

## 题目描述

给定一个正整数 $N$、一个非负整数 $K$，以及一个长度为 $N$ 的非负整数序列 $A=(A_1, A_2, \ldots, A_N)$。

请计算有多少对整数 $(L, R)$ 满足 $1 \leq L \leq R \leq N$，并且 $\operatorname{mex}(\{A_L, A_{L+1}, \ldots, A_R\}) = K$。

mex 的定义：对于一个非负整数的有限集合 $S$，$\operatorname{mex}(S)$ 被定义为不属于 $S$ 的最小非负整数 $x$。

## 输入格式

输入将以下述格式从标准输入读入。

> $N$ $K$ $A_1$ $A_2$ $\ldots$ $A_N$

## 输出格式

输出满足条件的 $(L,R)$ 的对数。

## 样例

### 样例输入 #1

```text
5 2
0 1 2 1 0
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
5 0
1 2 3 4 5
```

### 样例输出 #2

```text
15
```

### 样例输入 #3

```text
10 2
0 1 1 3 1 0 2 1 0 4
```

### 样例输出 #3

```text
11
```

## 提示

### 样例解释 1

满足条件的 $(L,R)$ 有 $(1,2)$ 和 $(4,5)$ 共 $2$ 对。

### 约束条件

- $1 \leq N \leq 2 \times 10^5$
- $0 \leq K \leq N$
- $0 \leq A_i \leq N$

由 ChatGPT 5 翻译

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：题解：AT_pakencamp_2023_day3_f MEX2

- 作者：XsIeEiKcEk（UID 1617786）
- 发布时间：2026-09-25 13:54
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/ryjvly8d

令 $\operatorname{MEX}(l, r)$ 表示 $\operatorname{MEX} (\{a_l, a_{l + 1}, \dots a_{r - 1}, a_r\})$。

首先，$\operatorname{MEX}(l, r) = k$ 当且仅当：
- $\forall t \in [0, k)$，$\exist i \in [l, r]$ 使得 $a_i = t$。
- $\nexists i \in [l, r]$ 使得 $a_i = k$。

设 $nxt_i$ 表示 $[i, n]$ 中最小满足 $a_t = k$ 的 $t$，若不存在则为 $n + 1$。\
注意到对于 $l \lt l_1 \le r$，一定有 $\operatorname{MEX}(l, r) \ge \operatorname{MEX}(l_1, r)$，故考虑使用双指针，先枚举 $l \in [1, n]$，找到最小的 $r$ 使得 $\operatorname{MEX}(l, r) = k$，记录答案 $ans \gets ans + \max(0, nxt_l - r)$ 即可。

时间复杂度 $O(n)$。

:::info[Code]{open}
```cpp line-numbers
#include <iostream>
using namespace std;
using ll = long long;

constexpr int MAXN = 2e5 + 10;

int n, k, a[MAXN], nxt[MAXN], r, cnt[MAXN], sum; // cnt_i (i \in [0, k)) 表示 i 出现的次数，sum 表示 i \in [0, k) 且 cnt_i > 0 的个数
ll ans;

int main() {
    ios :: sync_with_stdio(0);
    cin.tie(0), cout.tie(0);
    cin >> n >> k;
    for (register int i = 1; i <= n; ++i) cin >> a[i];
    
    if (!k) { // 特判
        int s = 0;
        for (register int i = 1; i <= n; ++i) {
            if (a[i]) ++s;
            else ans += 1ll * s * (s + 1) / 2;
        }
        ans += 1ll * s * (s + 1) / 2;
        cout << ans;
        return 0;
    }
    
    int lst = n + 1;
    for (register int i = n; i; --i) { // 预处理 nxt
        if (a[i] == k) lst = i;
        nxt[i] = lst;
    }

    for (register int l = 1; l <= n; ++l) {
        while (r < n && sum < k) {
            ++r;
            if (a[r] < k) sum += !(cnt[a[r]]++); // 只需记录 [0, k) 的，下同
        }
        if (sum == k) {
            ans += max(0, nxt[l] - r);
            if (a[l] < k) sum -= !(--cnt[a[l]]);
        }
        else break;
    }

    cout << ans;
    return 0;
}
```
:::

---

### 题解 2：题解：AT_pakencamp_2023_day3_f MEX2

- 作者：pbds_（UID 1820333）
- 发布时间：2026-02-10 19:38
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/txhzbsw1

首先暴力是 $O(n^2)$ 的，不可行。

考虑枚举区间右端点 $r$，由于区间左端点往左移动的时候区间 $\operatorname{mex}$ 是单调不降的，所以考虑二分 $l_1$ 和 $l_2$，其中 $l_1$ 是使区间 $[l_1,r]$ 的 $\operatorname{mex}$ 大于 $k$ 的最大数，$l_2$ 是使区间 $[l_2,r]$ 的 $\operatorname{mex}$ 大于等于 $k$ 的最大数，则当 $l$ 在 $(l_1,l_2]$ 内时，区间 $[l,r]$ 的 $\operatorname{mex}$ 都等于 $k$，因此对答案的贡献为 $l_2-l_1$。

区间查询 $\operatorname{mex}$ 可以用权值线段树，对于每个值维护这个值上一次出现的位置，查询 $[l,r]$ 区间的 $\operatorname{mex}$ 可以在线段树上二分，找到最小的上一次出现的位置小于 $l$ 的值，就是区间的 $\operatorname{mex}$。因为从左到右枚举右端点，所以可以动态更新，不需要可持久化。

分析一下时间复杂度，对于枚举到的每个右端点，只需要进行 $O(\log n)$ 次区间查询，每次查询时间复杂度 $O(\log n)$，一共有 $n$ 个可能的右端点，因此总时间复杂度为 $O(n \log^2n)$。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=(1<<18)+5,M=2e5+1;
struct qry{
    int l,r,idx;
}q[N];
int a[N],p[N<<1],ans[N];
bool cmp(qry a,qry b){
    return a.r<b.r;
}
void update(int k,int l,int r,int x,int v){
    if(l==r){
        p[k]=v;
        return;
    }
    int mid=l+r>>1;
    if(x<=mid)update(k<<1,l,mid,x,v);
    else update(k<<1|1,mid+1,r,x,v);
    p[k]=min(p[k<<1],p[k<<1|1]);
}
int query(int k,int l,int r,int x){
    if(l==r)return l;
    int mid=l+r>>1;
    if(p[k<<1]<x)return query(k<<1,l,mid,x);
    else return query(k<<1|1,mid+1,r,x);
}
int main(){
    ios::sync_with_stdio(0);cin.tie(0);
    int n,k;
    cin>>n>>k;
    for(int i=1;i<=n;i++)cin>>a[i];
    long long ans=0;
    for(int i=1;i<=n;i++){
        update(1,1,M,a[i]+1,i);
        int l=1,r=i,x=0,y=0;
        while(l<=r){
            int mid=l+r>>1;
            if(query(1,1,M,mid)-1>=k){
                x=mid;
                l=mid+1;
            }
            else r=mid-1;
        }
        l=1,r=i;
        while(l<=r){
            int mid=l+r>>1;
            if(query(1,1,M,mid)-1>k){
                y=mid;
                l=mid+1;
            }
            else r=mid-1;
        }
        ans+=x-y;
    }
    cout<<ans<<'\n';
}
```

---

