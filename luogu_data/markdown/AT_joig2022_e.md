# AT_joig2022_e エゴイ展 (EGOI Exhibition)

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：1000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_joig2022_e

## 题目描述

在 JOI 美术馆里，有 $N$ 幅画按顺序排成一列。馆中展示的画总共有 $M$ 个种类，种类编号从 $1$ 到 $M$。排在左边第 $i$ 幅画（$1 \le i \le N$）的种类是 $A_i$，其价值为 $V_i$。**注意：$V_i$ 可以是负数。**

下个月，JOI 美术馆将举办「Egoi 展 2022」，预计届时将吸引大量游客。为了美化展览效果，馆长理惠决定撤下一些画，以确保相邻的画不属于同一类型。

此外，为了增加展览的吸引力，她希望剩余画的价值总和尽可能大。

请编写程序，计算在给定的 $N$ 幅画、及其种类与价值信息下，所能保留的画的最大价值总和。

## 输入格式

输入数据以以下格式提供：

> $N$ $M$ $A_1$ $V_1$ $A_2$ $V_2$ $\ldots$ $A_N$ $V_N$

## 输出格式

输出一个数，为剩余画的最大价值总和。

## 样例

### 样例输入 #1

```text
3
1
1 107
1 123
1 100
```

### 样例输出 #1

```text
123
```

### 样例输入 #2

```text
4
3
1 204
2 168
2 277
1 219
```

### 样例输出 #2

```text
700
```

### 样例输入 #3

```text
3
2
1 5
2 -1
1 5
```

### 样例输出 #3

```text
9
```

### 样例输入 #4

```text
6
4
1 -123
2 -123
3 -123
4 -123
4 -123
3 -123
```

### 样例输出 #4

```text
0
```

### 样例输入 #5

```text
30
4
2 -1358
4 -1405
4 2003
3 -1148
2 -1527
2 -2015
4 -2910
1 2133
2 2185
1 2249
3 1058
1 -1907
2 -3190
1 -2701
3 -2640
1 1685
3 1855
4 2398
3 -3158
2 1947
3 2947
2 -2197
4 1398
2 -3011
4 -1971
1 -2829
1 3094
2 2704
4 -2592
3 2910
```

### 样例输出 #5

```text
30566
```

## 提示

### 约束条件

- $1 \le N \le 150\,000$
- $1 \le M \le N$
- $1 \le A_i \le M$ （$1 \le i \le N$）
- $-10\,000 \le V_i \le 10\,000$ （$1 \le i \le N$）
- 所有输入数据均为整数

### 子任务

1. （4 分）$M = 1$，$N \le 15$，$V_i \ge 1$ （$1 \le i \le N$）
2. （17 分）$V_i \ge 1$ （$1 \le i \le N$）
3. （21 分）$N \le 15$
4. （27 分）$N \le 100$
5. （19 分）$M \le 100$
6. （12 分）无其他限制

### 评分细则

所提交的代码将在评测系统中进行自动测试。程序若能在所有子任务测试数据上给出正确结果，则被认为通过该子任务。

每次提交的得分等于其正确通过的子任务所获得分数的总和。

最终得分取所有提交中的最高得分。

在「提交结果」页面的「我的得分情况」中可以查看当前得分。

### 示例解释

- 示例 1：如果只保留左数第二幅画，价值总和为 $V_2 = 123$。该示例满足所有子任务的限制。
  
- 示例 2：如果保留左数第 1、3 和 4 幅画，总价值为最大。该示例满足子任务 2、3、4、5 和 6 的限制。
  
- 示例 3：保留所有画是最优方案。该示例满足子任务 3、4、5 和 6 的限制。
  
- 示例 4：最优解是不留任何画。该示例满足子任务 3、4、5 和 6 的限制。

- 示例 5: 此示例满足子任务 4、5 和 6 的限制。

 **本翻译由 AI 自动生成**

## 题解（共 7 篇，已抓取 7 篇）

### 题解 1：题解：AT_joig2022_e エゴイ展 (EGOI Exhibition)

- 作者：Meovow（UID 737873）
- 发布时间：2026-10-25 16:04
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/u43hd10l

## [题目传送门](https://www.luogu.com.cn/problem/AT_joig2022_e)

### Solution

首先有一个简单的状态：$dp_i$ 表示选出来的画以 $i$ 结尾。那么我们可以得出一个比较显然的转移：$dp_i = \max(dp_i, dp_j + v_i)$。但是我们发现这样会超时，于是使用线段树优化。

:::success[AC code：]
```cpp
#include <bits/stdc++.h>
#define int long long

using namespace std;

const int N = 150005;

int n, m, dp[N], a[N], v[N];

struct Segment_Tree {
    struct Tree {
        int maxx;
    } tr[N << 2];
    void Pushup (int i) {
        tr[i].maxx = max(tr[i << 1].maxx, tr[i << 1 | 1].maxx);
    }
    void Modify (int i, int l, int r, int x, int val) {
        if (x <= l && r <= x) {
            tr[i].maxx = max(val, tr[i].maxx);
            return ;
        }
        int Mid = l + r >> 1;
        if (x <= Mid) {
            Modify(i << 1, l, Mid, x, val);
        }
        if (x > Mid) {
            Modify(i << 1 | 1, Mid + 1, r, x, val);
        }
        Pushup(i);
    }
    int Query (int i, int l, int r, int L, int R) {
        if (L <= l && r <= R) {
            return tr[i].maxx;
        }
        int Mid = l + r >> 1, res = INT_MIN;
        if (L <= Mid) {
            res = max(Query(i << 1, l, Mid, L, R), res);
        }
        if (R > Mid) {
            res = max(Query(i << 1 | 1, Mid + 1, r, L, R), res);
        }
        return res;
    }
}Tr;

signed main() {
    ios::sync_with_stdio(false);
    cin.tie(0), cout.tie(0);
    cin >> n >> m;
    for (int i = 1; i <= n; i++) {
        cin >> a[i] >> v[i];
    }
    for (int i = 1; i <= n; i++) {
        int num1 = (a[i] != 1 ? Tr.Query(1, 1, n, 1, a[i] - 1) : 0), num2 = (a[i] != m ? Tr.Query(1, 1, n, a[i] + 1, m) : 0);
        dp[i] = max (dp[i], max(num1, num2)) + v[i];
        Tr.Modify (1, 1, n, a[i], dp[i]);
    }
    cout << Tr.Query(1, 1, n, 1, m);
    return 0;
}
```
:::

---

### 题解 2：joig2022_e 题解

- 作者：_ChiFAN_（UID 520748）
- 发布时间：2023-05-08 22:32
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/1n511o7g

设计 $f_i$ 表示以第 $i$ 个数结尾的选择的最大值。

有 $f_i = f_j + a_i$（$type_i \not = type_j$）。

发现可以选择的种类其实构成两段连续区间。

所以维护使得 $type_x = i$ 的所有 $x$ 的 $f_x$ 最大值。

这个用线段树可以很简洁的维护。

于是就 $O(n \log n)$ 地做完了。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int inf = 1e18+7;
const int maxn=150010;
int dp[maxn];
int type[maxn],a[maxn],n,m,ans;
int tree[maxn*4];
void pushup(int x)
{
  tree[x]=max(tree[x*2],tree[x*2+1]);
}
void add(int now,int val,int l,int r,int x)
{
  if(l==r)
  {
    tree[x]+=val;
    return ;
  }
  int mid=(l+r)/2;
  if(now<=mid)
    add(now,val,l,mid,x*2);
  else
    add(now,val,mid+1,r,x*2+1);
  pushup(x);
  return ;
}
int question(int L,int R,int l,int r,int x)
{
  if(R>n||L<1||R<L)
    return 0;
  if(L<=l&&R>=r)
  {
    return tree[x];
  }
  int mid=(l+r)/2,res=-inf;
  if(L<=mid)
    res=max(res,question(L,R,l,mid,x*2));
  if(R>mid)
    res=max(res,question(L,R,mid+1,r,x*2+1));
  return res;
}
signed main()
{
  ios::sync_with_stdio(0);
  cin.tie(0);
  cout.tie(0);
  for(int i=0;i<maxn*4;i++) tree[i]=-inf; 
  cin>>n>>m;
  for(int i=1;i<=n;i++)
    cin>>type[i]>>a[i];
  dp[1]=a[1];
  ans=max(ans,dp[1]);
  add(type[1],inf,1,m,1);
  add(type[1],a[1],1,m,1);
  for(int i=2;i<=n;i++)
  {
      dp[i]=max(question(1,type[i]-1,1,m,1),max(question(type[i]+1,m,1,m,1),0*1ll))+a[i];
      if(dp[i]>question(type[i],type[i],1,m,1))
      {
        int u=question(type[i],type[i],1,m,1);
        add(type[i],-u,1,m,1);
        add(type[i],dp[i],1,m,1);
      }
      ans=max(ans,dp[i]);
  }
  cout<<ans;
}
```

---

### 题解 3：题解：AT_joig2022_e エゴイ展 (EGOI Exhibition)

- 作者：lyz0423（UID 1424291）
- 发布时间：2026-10-27 22:15
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/35sy9ous

## 题意
选取一个子序列，使得相邻的 $a_i$ 不相同，求 $v_i$ 的和的最大值。
## 暴力思路
枚举选 $i$ 为结尾最大价值，再枚举上一个的 $j$，如果 $a$ 不相同，即可更新。
## 思路
因为只要判断和上一个的 $a_i$ 想不想同即可，所以只需存最大值，次大值和最大的 $a$ 即可。
## 代码
```cpp
#include<bits/stdc++.h>
#define int long long
#define inf 1e18
using namespace std;
int n, m, ans, mx, cmx, x, b[200005], v[200005];
void solve() {
	cin >> n >> m;
	for (int i = 1; i <= n; i++) cin >> b[i] >> v[i];
	for (int i = 1; i <= n; i++) {
		int w = 0;
		if (b[i] == x) {
			w = cmx + v[i];
			if (w > mx) mx = w;
		} else {
			w = mx + v[i];
			if (w > mx) cmx = mx, mx = w, x = b[i];
			else cmx = max(cmx, w);
		}
		ans = max(ans, w);
	}
	cout << ans;
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(nullptr), cout.tie(nullptr);
//    freopen("art.in", "r", stdin);
//    freopen("art.out", "w", stdout);
	int T = 1;
//    cin >> T;
	while (T--) solve();
	return 0;
}
```

---

### 题解 4：题解：AT_joig2022_e エゴイ展 (EGOI Exhibition)

- 作者：_JX__（UID 736634）
- 发布时间：2026-10-27 21:41
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/12k1m70x

## 题意简化：
找到一个子序列，需要相邻两个的类型不能一样，求权值和的最大值。
## 思路：
可以记录一个最大值以及它的类型。再记录一个与最大值不是同一个类型的最大值。

只有三种情况
- 和最大值类型一样。用当前权值 + 次大值。需要注意最大值是否会被更新。
- 和次大值类型一样。用当前权值 + 最大值。需要注意最大值和次大值是否会被更新。
- 和最大值，次大值都不一样。同第二种情况。

## 代码：
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=2e5+5;
int t[N],a[N],dp[N],Max1=0,Max2=0,x=0,ans=0;//Max1记录最大值,x记录其类型，Max2记录与最大值不是同一个类型的最大值（次大值）
signed main()
{
	int n,m;
	cin>>n>>m;
	for(int i=1;i<=n;i++)
		cin>>t[i]>>a[i];
	for(int i=1;i<=n;i++)
	{
		if(t[i]==x)//第一种情况
		{
			dp[i]=Max2+a[i];
			if(Max1<dp[i])
				Max1=dp[i];
		}
		else//第二，三种情况
		{
			dp[i]=Max1+a[i];
			if(dp[i]>Max1)
			{
				Max2=Max1;
				Max1=dp[i];
				x=t[i];
			}
			else
				Max2=max(Max2,dp[i]);
		}
		ans=max(ans,dp[i]);
	}
	cout<<ans;
	return 0;
}
```

---

### 题解 5：题解：AT_joig2022_e エゴイ展 (EGOI Exhibition)

- 作者：_starry_night（UID 1051283）
- 发布时间：2026-10-27 21:56
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9osztge9

### [题目传送门](https://www.luogu.com.cn/problem/AT_joig2022_e)

## 解题思路：
- 本题只要区分类型是否和上一个一样即可。
- 所以可以记录一个最大值，记录这个最大值的类型，记录一个和最大值不一样类型之中剩余的最大值。
- 则对于查询 $t$，只有可能从 上述两个值之中查询。
- 此时这种方法的实现，时间复杂度是 $O(n)$。

## AC Code：
```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int maxn = 1e6 + 7;
int t[maxn];
int a[maxn];
int dp[maxn];
int maxx1 = 0;
int maxx2 = 0;
int x = 0, ans = 0;
signed main()
{
    int n, m;
    cin >> n >> m;
    for (int i = 1; i <= n; i++)
    {
        cin >> t[i] >> a[i];
    }
    for (int i = 1; i <= n; i++)
    {
        if (t[i] == x)
        {
            dp[i] = maxx2 + a[i];
            if (maxx1 < dp[i])
            {
                maxx1 = dp[i];
            }
        }
        else
        {
            dp[i] = maxx1 + a[i];
            if (dp[i] > maxx1)
            {
                maxx2 = maxx1;
                maxx1 = dp[i];
                x = t[i];
            }
            else
            {
                maxx2 = max(maxx2, dp[i]);
            }
        }
        ans = max(ans, dp[i]);
    }
    cout << ans << endl;
    return 0;
}
```

---

### 题解 6：题解：AT_joig2022_e エゴイ展 (EGOI Exhibition)

- 作者：kumi125（UID 1900754）
- 发布时间：2026-10-27 21:41
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/g5ajn7kx

# [AT_joig2022_e エゴイ展 (EGOI Exhibition)](https://www.luogu.com.cn/problem/AT_joig2022_e)
## 题意
给定 $n$ 个物品，每个物品有类型和权值，求取出一个子序列且相邻两个的类型不同的权值最大值。

## 思路
很显然我们可以设 $dp_i$ 表示前 $i$ 个物品，最后一个取 $i$ 的最大权值，则转移就是从前面所以类型不同的位置，即：

$$dp_{i} = \max\{dp_j + v_i\}\;(j < i,a_i \le a_j)$$

我们直接处理这个不太可行，所以可以把最大值分为两个部分，$[1,a_i - 1]$ 和 $[a_i + 1,m]$ 这些类型的答案最大值。

那现在问题就转换为一个动态单点修改，区间查询，直接上线段树。

首先对于同一个类型的值，只需要看最大的，所以可以用线段树维护出类型区间的 $dp$ 的最大值。

```cpp
#include<bits/stdc++.h>
#define ll long long
#define ull unsigned long long
using namespace std;
const ll N = 2e5 + 5;
const ll M = 1e5 + 5;
const ll INF = 1e19;
const ll MOD = 1e9 + 7;
ll n,m,a[N],w[N],tree[N << 2],dp[N],mx[N],ans;
void pushup(int u){
	tree[u] = max(tree[u * 2],tree[u * 2 + 1]);
}
void modify(int u,int l,int r,int x,int k){
	if(l > x || r < x) return;
	if(l == r){
		tree[u] = k;
		return;
	}
	int mid = (l + r) >> 1;
	modify(u * 2,l,mid,x,k);
	modify(u * 2 + 1,mid + 1,r,x,k);
	pushup(u);
}
ll query(int u,int l,int r,int ql,int qr){
	if(qr > m || ql < 1 || ql > qr) return -INF;
	if(l > qr || r < ql) return 0;
	if(ql <= l && r <= qr){
		return tree[u];
	}
	int mid = (l + r) >> 1;
	ll L = query(u * 2,l,mid,ql,qr),R = query(u * 2 + 1,mid + 1,r,ql,qr);
	return max(L,R);
}
void work(){
	cin >> n >> m;
	for(int i = 1;i <= n;i++){
		cin >> a[i] >> w[i];
	}
	for(int i = 0;i < N * 4;i++){
		tree[i] = -INF;
	}
	dp[1] = w[1]; //初始第一个
	modify(1,1,m,a[1],dp[1]);
	mx[a[1]] = dp[1];
	ans = max(ans,dp[1]);
	for(int i = 2;i <= n;i++){
		dp[i] = max(max(query(1,1,m,1,a[i] - 1),query(1,1,m,a[i] + 1,m)),0LL) + w[i]; //前半部分和后半部分
		if(dp[i] > mx[a[i]]){ //超过当前类型的最大值
			modify(1,1,m,a[i],dp[i]);
			mx[a[i]] = dp[i];
		}
		ans = max(ans,dp[i]);
	}
	cout << ans << "\n";
}
int main(){
	ios::sync_with_stdio(false);
	cin.tie(nullptr);cout.tie(nullptr);
	//freopen(".in","r",stdin);
	//freopen(".out","w",stdout);
	int oT_To = 1;
	//cin >> oT_To;
	while(oT_To--){ work();}
	return 0;
}
```

---

### 题解 7：题解：AT_joig2022_e エゴイ展 (EGOI Exhibition)

- 作者：Clare613（UID 730276）
- 发布时间：2026-10-25 16:07
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/clo1qwk8

## 思路：
题目要求找到一个子序列使得相邻颜色不同的情况下找到最大的答案，考虑 DP。

显然的，我们可以维护最大值和次大值使得颜色不同，对于新的一个点，我们可以判断：
- 如果该点和最大值颜色相同，用次大值。
- 反之就直接用最大值。

算完答案后更新最大值和次大值即可。
## code：
```cpp
#include<bits/stdc++.h>
using namespace std;
const int NA=2e5+5;
int n,m;
int a[NA],v[NA];
int dp[NA];
int ans=0;
int max1,id1,max2,id2; 
int main(){
	cin>>n>>m;
	for(int i=1;i<=n;i++){
		cin>>a[i]>>v[i]; 
	}
	for(int i=1;i<=n;i++){
		if(a[i]!=id1){
			dp[i]=max1+v[i];
			if(max1<dp[i]){
				id2=id1;
				max2=max1;
				id1=a[i];
				max1=dp[i];
			}
			else if(max2<dp[i]){
				id2=a[i];
				max2=dp[i];
			}
		}
		else{
			dp[i]=max2+v[i];
			if(max1<dp[i]){
				id1=a[i];
				max1=dp[i];
			}
		}
		ans=max(ans,dp[i]);
	}
	cout<<ans;
	return 0;
} 
```

---

