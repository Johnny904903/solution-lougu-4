# CF67D Optical Experiment

- 难度：提高+/省选−（difficulty=4）
- 标签：动态规划 DP, 贪心, 二分, 树状数组
- 提供者：洛谷
- 时间限制：5000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF67D

## 题目描述

如图所示，有 $n$ 条光线从矩形上边的 $n$ 个洞射入矩形区域后从下边的 $n$ 个洞射出。

已知从第 $i$ 个洞射入的光线编号为 $x_i$，从第 $i$ 个洞射出的光线编号为 $y_i$，要求从这 $n$ 条光线中选出最多数量的光线，使得这些光线中任意两条都会在矩形区域内相交。

## 输入格式

第一行一整数 $n$ $(1 \leq n \leq 10^6)$ 表示光线数量，之后 $n$ 个整数 $x_i$ 表示从第 $i$ 个洞射入的光线编号，最后 $n$ 个整数 $y_i$ 表示从第 $i$ 个洞射出的光线编号。

## 输出格式

输出所选光线数量最大值。

## 样例

### 样例输入 #1

```text
5
1 4 5 2 3
3 4 2 1 5
```

### 样例输出 #1

```text
3
```

### 样例输入 #2

```text
3
3 1 2
2 3 1
```

### 样例输出 #2

```text
2
```

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：题解：CF67D Optical Experiment

- 作者：whisper_Luo（UID 2163275）
- 发布时间：2026-12-20 10:44
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/3akrllht

> 任我飞奔吧    
> 迎着烈日和飞沙

好吧其实我写这题的时候一直在听风之子qwq。

令 $a_i.x$ 表示 $i$ 点入射点，$a_i.y$ 表示出射点。

首先我们发现两条线相交当且仅当 $a_i.x$ 与 $a_j.x$ 的大小关系与 $a_i.y, a_j.y$ 的大小关系相反。
::::info[人话版]
就是当 $a_i.x < a_j.x$ 时必须满足 $a_i.y > a_j.y$，$a_i.x > a_j.x$ 时必须满足 $a_i.y < a_j.y$。
::::

这不就是二维偏序（的思想）吗？

::::info[什么？你不知道二维偏序的思想是啥？]
二维偏序的思想就是，当你有一个全是二维点的序列，就比如 $[\{1, 2 \}, \{8, 6 \}, \{4, 7 \}……]$，然后此时我们需要每个点里面的两个元素分开来有一个顺序关系，也就是 $a_i.x < a_j.x, a_i.y < a_j.y$（显然这里的符号可以改变）然后我们就可以利用偏序消掉一维，就是当需要 $a_i.x < a_j.x$ 时，我们可以按照 $x$ 从小到大排序，那么就只需要按顺序处理 $y$ 就行了。

什么？你还是没有听懂？那你在评论区问吧。
::::

然后当我们按 $x$ 从小到大排完序之后，发现现在要求的最多线的个数就是 $y$ 的最长下降子序列（其实我一开始写的是 $n^2$ dp，然后才发现 $n$ 有 $10^6$）。

::::info[什么？你不会 $n \log n$ 最长下降子序列？]
这不就跟 $n \log n$ 的最长上升子序列差不多吗？

[什么？你还是不会？](https://www.luogu.com.cn/article/445kyg0y)
::::

::::info[代码]
```cpp
#include <bits/stdc++.h>

using namespace std;
using ll = long long;

const int N = 1e6 + 6;

struct Node {
  int x, y;
} a[N];

int n, dp[N], len;

int main() {
  ios::sync_with_stdio(0), cin.tie(0);
  cin >> n;
  for (int i = 1, qwq; i <= n; i++) {
    cin >> qwq;
    a[qwq].x = i;
  }
  for (int i = 1, qwq; i <= n; i++) {
    cin >> qwq;
    a[qwq].y = i;
  }
  sort(a + 1, a + n + 1, [](const Node &i, const Node &j) { return i.x < j.x; });
  for (int i = 1; i <= n; i++) {
    int l = 1, r = len, qwq = len + 1;
    while (l <= r) {
      int mid = (l + r) >> 1;
      if (dp[mid] <= a[i].y) {
        qwq = mid;
        r = mid - 1;
      } else {
        l = mid + 1;
      }
    }
    dp[qwq] = a[i].y;
    len = max(len, qwq);
  }
  cout << len;
  return 0;
}
```
::::

显然时间复杂度是 $O(n \log n)$。

---

### 题解 2：题解：CF67D Optical Experiment

- 作者：xiaomazai（UID 1549289）
- 发布时间：2026-11-13 16:29
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/mgskvhvz

## 题目大意

给定 $n$ 条光线，第 $i$ 条从矩形上端的 $x_i$ 点射入，从矩形下端的 $y_i$ 点射出。

## 算法
最长上升子序列

## 思路分析
我们发现**若 $2$ 条线段 $i$ 和 $j$ 相交，则当且仅当 $x_i < x_j$ 且 $y_i > y_j$**。所以我们可已考虑将 $x$ 数组倒序排序，并在 $y$ 数组上求**最长上升子序列**。

## 单调上升子序列
我们发现 $n \le 10^6$，所以不能使用普通的 $n^2$ 算法，需要使用 $n \ log \ n$。

我们设 $dp_i$ 表示当最长上升子序列长度为 $i$ 时，最后一个数字。

对于转移，我们分类讨论：

1. 若 $a_i > dp_{len}$，则 $len+1, \ dp_{len}=a_i$；
2. 否则，我们二分查找 $a_1$ 到 $a_{len}$ 中第一个大于 $a_i$ 的数字，并将 $dp_{len}$ 设为 $a_i$（可以使用贪心的想法发现**现在用更小的 $x$ 作为结尾，不会变差，反而更有利于后面接元素**）。
   
最后的最长上升子序列的长度为 $len$。

## 代码
```cpp
#include <bits/stdc++.h>
using namespace std;

#define ll long long
#define ld long double
#define ull unsigned long long

#define pii pair<int,int>
#define fs first
#define sc second

#define N 1000010

// 快读
ll read()
{
    ll c=getchar(),f=1,k=0;
    for(;!isdigit(c);c=getchar()) if(c=='-') f=-1;
    for(;isdigit(c);c=getchar()) k=(k<<3)+(k<<1)+(c^48);
    return k*f;
}

int T,n;
int a[N];
int mp[N];
int len=1;
int dp[N];
void solve()
{
    n=read();
    for(int i=n;i>=1;i--) mp[read()]=i;
    for(int i=1;i<=n;i++) a[i]=mp[read()];
    // 最长上升子序列
    dp[len]=a[1];
    for(int i=2;i<=n;i++)
    {
        if(a[i]>dp[len]) dp[++len]=a[i];
        else dp[lower_bound(dp+1,dp+1+len,a[i])-dp]=a[i];
    }
    printf("%d",len);
}
int main()
{
    T=1;
    while(T--) solve();
    return 0;
}

```

完结撒花 ~~~

---

### 题解 3：题解：CF67D Optical Experiment

- 作者：Seren_blingbling（UID 1620320）
- 发布时间：2026-03-31 16:12
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/59q1dgob

### [Problem - 67D - Codeforces](https://codeforces.com/problemset/problem/67/D)
**最长上升子序列好题**
### 题目简述
要求要选出几个光线，使它们任意两条都会相交。
### 思路
上下找最长对称的长度。把上边数组反过来，找到下边数组匹配的即可，这样选择的数组才是任意两条都会匹配，比如下边的 a 一定会和 bcd 光线相交。
```
a b c d
d c b a
```
::::info[简单证明]
设两条光线 $i, j$，若它们在上边位置满足 $u_i < u_j$，则要在矩形内相交，必有 $d_i > d_j$；反之若 $d_i < d_j$，两条线不会相交。
::::

因而，一个两两相交的光线集合，按上边位置正着排序后，下边位置必然下降。反过来，若某组光线按上边反着排序后，下边位置上升，则**任意两条光线顺序相反，必然相交**。

所以题目等价于求**最长上升子序列**。

首先先映射一下编号，以样例 1 为例：
```
(5 4 3 2 1) (上面编号)
 1 4 5 2 3
 
 得到映射：
	1 -> 5  
	4 -> 4  
	5 -> 3  
	2 -> 2  
	3 -> 1

 3 4 2 1 5
(1 4 2 5 3) (下面映射)
```

还有需要注意一下时间复杂度，因为 $1 \le n \le 10^{6}$，所以要用 $O(n \log n)$ 的最长上升子序列解决。

### 代码如下：
```cpp
#include <bits/stdc++.h>
using namespace std;
#define LL long long
#define double long double
#define endl '\n'
const LL mod = 998244353;
const int N = 1e6 + 10;
int a[N], dp[N];
int mp[N];

int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    cout.tie(0);
    int n;
    cin >> n;
    for (int i = n; i >= 1;i--){//反着建立映射
        int x;
        cin >> x;
        mp[x] = i;
    }
    for (int i = 1; i <= n;i++){
        int x;
        cin >> x;
        a[i] = mp[x];//映射下边的数组
    }
    //最长上升子序列 O(nlogn)板子
    int len = 1;
    dp[len] = a[1];
    for (int i = 2; i <= n;i++){
        if(a[i]>dp[len]){
            dp[++len] = a[i];
        }else{
            int j = lower_bound(dp + 1, dp + 1 + len, a[i]) - dp;
            dp[j] = a[i];
        }
    }
    cout << len << endl;
}
```
[提交结果](https://codeforces.com/problemset/submission/67/368948503)

类似题目 [P1439 两个排列的最长公共子序列 - 洛谷](https://www.luogu.com.cn/problem/P1439?utm_source=chatgpt.com)

---

### 题解 4：题解 CF67D 【Optical Experiment】

- 作者：liuyongle（UID 108103）
- 发布时间：2020-08-26 16:28
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/109mjgz4

#### 题意简述：

> 有 $n$ 条光线从矩形上边的 $n$ 个洞射入矩形区域后从下边的 $n$ 个洞射出。

> 已知从第 $i$ 个洞射入的光线编号为 $x_i$，从第 $i$ 个洞射出的光线编号为 $y_i$，要求从这 $n$ 条光线中选出最多数量的光线，使得这些光线中任意两条都会在矩形区域内相交。

#### 思路分析

根据题意，所选光线按照射入洞口编号经过sort排序后，其射出洞口编号必然是倒序的。因此对所有光线按射入洞口编号排序后对其射出洞口编号求最长上升（不下降）子序列（即为 LIS）即可。

#### 细节处理及注意事项

1. 最大值最好开到 `0x3f3f3f3f`，这是int类型最大值；
2. 不要类型定义 `typedef pair<int,int> pii;`，这样编译器会报错，如果一定要定义建议用 `define` 而不是 `typedef`。

代码：

```cpp
#include<bits/stdc++.h>

using namespace std;

const int INF=0x3f3f3f3f,N=1e6+5;

pair<int,int> p[N];
int a[N],dp[N],n;

inline int read() { //快读，加快输入速度
    int res=0,fh=1;
    char ch=getchar();
    while((ch>'9'||ch<'0')&&ch!='-')
        ch=getchar();
    if(ch=='-')
        fh=-1,ch=getchar();
    while(ch>='0'&&ch<='9')
        res=res*10+ch-'0',ch=getchar();
    return fh*res;
}

int LIS() {
    for(int i=1;i<n;++i)
        dp[i]=INF;
    dp[0]=a[0];
    int len=1;
    for(int i=1;i<n;++i)
        if(a[i]>dp[len-1])
            dp[len++]=a[i];
        else
            dp[lower_bound(dp,dp+n,a[i])-dp]=a[i]; 
    return len;
}

int main()  {
    scanf("%d",&n);
    for(int i=0;i<n;++i)
        a[read()-1]=i;
    for(int i=0;i<n;++i)
        p[i].first=a[i];
    for(int i=0;i<n;++i)
        a[read()-1]=i;
    for(int i=0;i<n;++i)
        p[i].second=a[i];
    sort(p,p+n);
    for(int i=0;i<n;++i)
        a[i]=p[n-1-i].second;
    printf("%d\n",LIS());
    return 0;
}
```

---

### 题解 5：CF67D 题解

- 作者：ys_kylin__（UID 924812）
- 发布时间：2024-02-27 13:37
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/fppy20c9

## 思路
通过观察，我们发现，要使所有线互相交叉，设有 $x$ 条线是交叉的，按照其中一边升序排好序。然后，第 $1$ 条线的另一边（未排序的）必定接着最大的洞，以此类推，第 $x$ 条线接着编号最小的洞。那么也就是一边排好序后求另一边的最长上升子序列。因为洞口编号独一无二，所以也可以是最长不下降子序列。注意数据范围，$O(n^2)$ 是无法通过的，需要用 $O(n\log n)$ 来做。
## code
```cpp
#include<bits/stdc++.h>
using namespace std;
inline int read() {
	int x=0; bool y=false;
	char ch=getchar();
	while(ch<'0' || ch>'9') y=(ch=='-'),ch=getchar();
	while(ch>='0' && ch<='9') x=(x<<3)+(x<<1)+(ch^'0'), ch=getchar();
	return y?-x:x;
}
inline void write(int x) {
	if(x<0)putchar('-'),x=-x;
	if(x>9) write(x/10);
	putchar(x%10+'0');
}
int n;
struct node {
	int x,y;
}jc[1000005];
int a[1000005],f[1000005];
int cmp(node x,node y) {
	return x.x>y.x;
}
int main(){
	scanf("%d",&n);
	for(int i=1;i<=n;i++) a[i]=read(),jc[a[i]].x=i;
	for(int i=1,x;i<=n;i++) x=read(),jc[x].y=i;
	sort(jc+1,jc+n+1,cmp);
	for(int i=1;i<=n;i++) {
		a[i]=jc[i].y;
	}//进行前期的处理
	for(int i=2;i<=n;i++) f[i]=0x3f3f3f3f;
    f[1]=a[1];
    int ans=1;
    for(int i=2;i<=n;i++){
        int j=lower_bound(f+1,f+1+ans,a[i])-f;//nlogn的最长不下降子序列
		if(j==ans+1) 
			f[++ans]=a[i];
		else f[j]=a[i];
    }
    printf("%d\n",ans);
	return 0;
}
```

---

