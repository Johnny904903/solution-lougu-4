# AT_abc259_e [ABC259E] LCM on Whiteboard

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc259_e

## 题目描述

白板上写有 $N$ 个整数 $a_1,\ldots,a_N$。  
其中，每个 $a_i$ 都可以用 $m_i$ 个素数 $p_{i,1} < \ldots < p_{i,m_i}$ 和正整数 $e_{i,1},\ldots,e_{i,m_i}$ 表示为 $a_i = p_{i,1}^{e_{i,1}} \times \ldots \times p_{i,m_i}^{e_{i,m_i}}$。  
你可以从这 $N$ 个整数中任选一个，将其改写为 $1$。  
请你求出，将其中一个整数改写为 $1$ 后，白板上 $N$ 个整数的最小公倍数可能出现的不同取值有多少种。

## 输入格式

输入以如下格式从标准输入读入。

> $N$ $m_1$ $p_{1,1}$ $e_{1,1}$ $\vdots$ $p_{1,m_1}$ $e_{1,m_1}$ $m_2$ $p_{2,1}$ $e_{2,1}$ $\vdots$ $p_{2,m_2}$ $e_{2,2}$ $\vdots$ $m_N$ $p_{N,1}$ $e_{N,1}$ $\vdots$ $p_{N,m_N}$ $e_{N,m_N}$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
4
1
7 2
2
2 2
5 1
1
5 1
2
2 1
7 1
```

### 样例输出 #1

```text
3
```

### 样例输入 #2

```text
1
1
998244353 1000000000
```

### 样例输出 #2

```text
1
```

## 提示

## 限制条件

- $1 \leq N \leq 2 \times 10^5$
- $1 \leq m_i$
- $\sum m_i \leq 2 \times 10^5$
- $2 \leq p_{i,1} < \ldots < p_{i,m_i} \leq 10^9$
- $p_{i,j}$ 是素数
- $1 \leq e_{i,j} \leq 10^9$
- 所有输入均为整数

## 样例解释 1

白板上的整数为 $a_1 = 7^2 = 49,\ a_2 = 2^2 \times 5^1 = 20,\ a_3 = 5^1 = 5,\ a_4 = 2^1 \times 7^1 = 14$。  
将 $a_1$ 改写为 $1$ 后，白板上的整数为 $1,20,5,14$，它们的最小公倍数为 $140$。  
将 $a_2$ 改写为 $1$ 后，白板上的整数为 $49,1,5,14$，它们的最小公倍数为 $490$。  
将 $a_3$ 改写为 $1$ 后，白板上的整数为 $49,20,1,14$，它们的最小公倍数为 $980$。  
将 $a_4$ 改写为 $1$ 后，白板上的整数为 $49,20,5,1$，它们的最小公倍数为 $980$。  
因此，改写后最小公倍数可能的取值为 $140,490,980$，所以本输入的答案为 $3$。

## 样例解释 2

白板上的整数可能非常大。

由 ChatGPT 4.1 翻译

## 题解（共 13 篇，已抓取 13 篇）

### 题解 1：[ABC259E] LCM on Whiteboard 题解

- 作者：FFTotoro（UID 556366）
- 发布时间：2022-10-22 22:16
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/km0jjbq3

本题显然我们可以用这种方法存储一个数：

用一个数组（可能是 `std::vector` 或其他的 STL 实现），每个元素是一个二元组，`first` 存的是底数，`second` 存的是指数。这样，最后我们可以统计出总共能产生多少个数，再丢到 set 里面去重一下即可。

现在我们来看看如何求这些数——可以根据最大公约数与最小公倍数的定义：

对于每个数判断它的某个质因数的次幂是不是所有中最高的，

- 如果不是最高的说明它对求出来的最小公倍数中分解的的这个质因数的次幂没有影响；

- 否则去除它外其他数的最小公倍数的这个质因数的次幂就是**其他数中的分解质因数中包含这个质因数次幂的最大值**。

这样，我们使用 `std::map` 可以很轻易地解决。

放代码：

```cpp
#include<bits/stdc++.h>
#define int long long
#define map unordered_map
using namespace std;
main(){
  ios::sync_with_stdio(false);
  cin.tie(0); cout.tie(0);
  int n,c=0; cin>>n;
  map<int,pair<int,int> > mp;
  vector<map<int,int> > p(n);
  set<vector<pair<int,int> > > s;
  for(int i=0;i<n;i++){
    int m; cin>>m;
    for(int j=1;j<=m;j++){
      int x,y; cin>>x>>y; p[i][x]=y;
      if(y>=min(mp[x].first,mp[x].second)){
        if(mp[x].first>mp[x].second)mp[x].second=y;
        else mp[x].first=y;
      }
    }
  }// 记录最高次幂
  for(int i=0;i<n;i++){
    vector<pair<int,int> > v;
    for(auto [f,e]:p[i])
      if(e==max(mp[f].first,mp[f].second)&&e>min(mp[f].first,mp[f].second)){
        v.push_back(make_pair(f,e-mp[f].second));
      }
    int sz=s.size();
    if(s.insert(v),s.size()>sz)c++;
  } // 求出最小公倍数并去重
  cout<<c<<endl;
  return 0;
}
```

---

### 题解 2：AT ABC259 E

- 作者：__YSC__（UID 743183）
- 发布时间：2024-01-12 11:54
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/71kwhoef

# 题目描述

给定 $N$ 个表示成 $A_i=\prod \limits_{j=1}^{M_i} P_{i,j}^{E_{i,j}}$ 的正整数 $A_i$，其中 $P_{i,j}$ 为质数。现在你要选择一个 $A_i$ 并将其变为 $1$。求有多少种可能的 $\operatorname{lcm}$。

# 思路

首先，我们可以得到 $\operatorname{lcm} = \prod \limits_{x\in \mathbb{P}} x^{\max \limits_{P_{i,j}=x}\{E_{i,j}\}}$，其中 $\mathbb{P}$ 表示质数集。如果一个 $A_i$ 中包含了某一个 $P_{i,j}^{\max \limits_{P_{x,y}=P_{i,j}}\{E_{x,y}\}}$ 并且只有 $A_i$ 包含，则当我们 $A_i \leftarrow 1$ 时 $\operatorname{lcm}$ 就会改变，否则不变。使用 `map` 统计最大值即可。

空间复杂度 $O(\sum \limits_{i=1}^N M_i)$，时间复杂度 $O(\sum \limits_{i=1}^N M_i \log (\sum \limits_{i=1}^N M_i))$

## 细节

注意还要统计 $\operatorname{lcm}$ 不变的情况。

## 代码

```cpp
#include<bits/stdc++.h>
using namespace std;

const int MAXN = 200001;

int n, m[MAXN], ans;
bool ok;
vector<int> p[MAXN], e[MAXN];
map<int, int> maxe, pos, cnt;

bool check(int x) {
  for(int i = 1; i <= m[x]; ++i) {
    if(pos[p[x][i]] == x) {
      return 1;
    }
  }
  ok = 1;
  return 0;
}

int main() {
  ios::sync_with_stdio(false), cin.tie(0), cout.tie(0);
  cin >> n;
  for(int i = 1; i <= n; ++i) {
    cin >> m[i];
    p[i].resize(m[i] + 1);
    e[i].resize(m[i] + 1);
    for(int j = 1; j <= m[i]; ++j) {
      cin >> p[i][j] >> e[i][j];
      if(maxe[p[i][j]] < e[i][j]) {
        maxe[p[i][j]] = e[i][j];
        pos[p[i][j]] = i;
      }else if(maxe[p[i][j]] == e[i][j]) {
        pos[p[i][j]] = 0;
      }
    }
  }
  for(int i = 1; i <= n; ++i) {
    ans += check(i);
  }
  cout << ans + ok;
  return 0;
}

```

---

### 题解 3：题解：AT_abc259_e [ABC259E] LCM on Whiteboard

- 作者：Ivan422（UID 662425）
- 发布时间：2024-06-27 12:37
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/3ppmfaly

题目大意：给出 $n$ 个分解质因数后的数，我们可以选择任意一个数将其设为 $1$，求操作后对所有数求最小公倍数的可能结果总数。

思路：首先看到数据范围，高精度显然已经存不下了，所以考虑其他方法。考虑求最小公倍数的性质，修改一个数只会对这个数分解后的质数有关，要是这个质数的次数是所有数对应质数次数的最大值有关。要是这个质数的次数不是最大值，那对其进行求最小公倍数显然没有变化。否则要是这个最大值没了，但是次大值依旧是与最大值相等，那也不会有变化。要是有一个变化，就说明这次修改产生了新的数，统计结果。要是一整个操作都没有影响，就是原数了。注意可能很多修改都没有作用，但是原数只能统计一次，就得开一个变量来判定是否出现原来的结果。最后输出即可。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=2e5+10;
int n,m[N],x,y,ans,fj;
vector<int>e[N],p[N];
map<int,int>fmx,smx;
signed main(){
    cin>>n;
    for(int i=1;i<=n;i++){
        cin>>m[i];
        for(int j=1;j<=m[i];j++){
            cin>>x>>y;
            p[i].push_back(x);
            e[i].push_back(y);
            if(y>fmx[x]){smx[x]=fmx[x];fmx[x]=y;}
            else if(y>smx[x]){smx[x]=y;}
        }
    }
    for(int i=1;i<=n;i++){
        for(int j=0;j<m[i];j++){
            if(e[i][j]==fmx[p[i][j]]&&e[i][j]!=smx[p[i][j]]){
                ans++;
                goto next;
            }
        }
        fj=1;
        next:;
    }
    cout<<ans+fj;
    return 0;
}
```

---

### 题解 4：Atcoder_abc259_e

- 作者：_5W1H_（UID 496271）
- 发布时间：2023-08-23 14:44
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/2dlvxfaa

## 题意
给定 $n$ 个数的质因数分解，将其中一个变为 $1$，问最后 $n$ 个数的最小公倍数的不同个数。

## 思路

观察第一个样例:

```
4
1
7 2
2
2 2
5 1
1
5 1
2
2 1
7 1
```

第一个数为 $49$

第二个数为 $20$

第三个数为 $5$

第四个数为 $14$

若删去第一个数 $49$，会将最小公倍数中的 $7$ 减少一个。

若删去第二个数 $20$，会将最小公倍数中的 $5$ 减少一个。

若删去第三个数 $5$，最小公倍数不变。

若删去第四个数 $14$，最小公倍数不变。

## 结论

我们会发现当且仅当这个数中有一项次数最大，且其他数的此项都 **严格小于** 这项的次数时，会多一个答案。

对于无贡献的数，只要有，答案也会加一。

## 代码

```cpp

#include <bits/stdc++.h>

using namespace std;

map<int, int> t;// t[x] 表示 x 中次数最大的是几次
map<pair<int, int>, int> z; // t[{x, y}]表示数是 x 次数是 y 的数有几个
vector<pair<int, int> > a[200010];

int main()
{
    int n;
    scanf("%d", &n);
    
    for (int i = 1; i <= n; i ++ ) 
    {
        int k;
        scanf("%d", &k);
        while (k -- )
        {
            int x, y;
            scanf("%d%d", &x, &y);
            a[i].push_back({x, y});
            t[x] = max(t[x], y);//这项中次数最大的有几次
            z[{x, y}] ++ ;
        }
    }
    
    int res = 0, p = 1;
    for (int i = 1; i <= n; i ++ )
    {
        bool chenge = false;//表示是否有变化
        for (int j = 0; j < a[i].size(); j ++ )
            if (z[a[i][j]] == 1 && t[a[i][j].first] == a[i][j].second)//z[a[i][j]] 表示 有没有和他次数一样的
                chenge = true;
        if (chenge == true) res ++ ;
        else res += p, p = 0;//处理没有变化的情况
    }
    
    cout << res;
    
    return 0;
}

```

---

### 题解 5：题解：AT_abc259_e [ABC259E] LCM on Whiteboard

- 作者：JIM_CY（UID 1829755）
- 发布时间：2026-12-05 19:07
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/fxj59b3z

# **[题目传送门](https://www.luogu.com.cn/problem/AT_abc259_e)**
~~本蒟蒻的第一篇绿色题解。~~

题目翻译成人话：有一堆数字，每个数字可以用一些数质数的次方相乘得到，此时假如把一个数改写成 1，问：这些数的 lcm 可能有几种取值？

第一眼最知道双精度根本存不下。但仔细看完题目后，我们会惊奇的发现：这些数的 lcm 就是 ta 们中每一个**不同质因数**的**最大次数**的**乘积**！所以我们只要看

1. 一个质数的次数是不是全部最大的**没有其一**，如果是的话，lcm 的值就和 ta 有关。

1. 如果不是的话，就不会对 lcm 造成影响。

知道了这两点，这题就很好写了，这里使用 map。

抄答案是不对的呢。~~当然抄了也没用。~~

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
struct INFO {
	int p, v;
};
int n, m, x, y, s;
bool f, z;
vector<INFO> a[200010];
unordered_map<int, INFO> c;
int main() {
	scanf("%d", &n);
	for (int i = 1; i <= n; ++i) {
		scanf("%d", &m);
		for (int j = 1; j <= m; ++j) {
			scanf("%d%d", &x, &y);
			a[i].push_back({x, y});
			if (y > c[x].p)
				c[x].v = c[x].p, c[x].p = y;
			else if (y > c[x].v)
				c[x].v = y;
		}
	}
	for (int i = 1; i <= n; ++i) {
		z = 0;
		for (const auto &j : a[i])
			if (j.v == c[j.p].p && j.v != c[j.p].v) {
				++s, z = 1;
				break;
			}
		if (!z) f = 1;
	}
	if (f) ++s;
	printf("%d", s);
	return 0;
}
```

这里就不附 ac 记录了。

---

### 题解 6：题解：AT_abc259_e [ABC259E] LCM on Whiteboard

- 作者：PC_cats（UID 1443902）
- 发布时间：2026-05-23 22:56
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/yo9ubm6t

# AT abc259 e 题解
## 题外话
吾去模拟赛竟然考这题，~~不写白不写。~~
## 题意
给你 $n$ 个等于 ${p_1}^{e_1}{p_2}^{e_2}\ldots {p_m}^{e_m}$ 的数（唯一分解），求去掉其中任何一个数，剩下数的最小公倍数的数量（去重）。
## 分析
将一堆数的最小公倍数唯一分解化，我们会发现：对于一个质因子 $p$，其在最小公倍数中的次数等于这些数里面的最大次数。

则我们可以维护每一个质因子的次数最大值，如果这个最大值只出现一次，那把它去掉这一部分就会改变，如果最大值不唯一，就会有其它的顶着，就变不了了。

所以对于每个数，看它有没有一个质因子的次数最高且唯一，就将答案加一。

**注意，如果循环完的答案比 $n$ 小，则另外还有一个结果（所有数的最小公倍数），将答案再加一即可。**
::::success[AC 代码]
~~记录懒得交了。~~
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
vector<pair<int,int>>bi[214514];
map<int,pair<int,int>>mp;
signed main(){
//	freopen("LCM.in","r",stdin);
//	freopen("LCM.out","w",stdout);
	int n,m,p,e;
	cin>>n;
	for(int i=1;i<=n;i++){
		cin>>m;
		for(int j=1;j<=m;j++){
			cin>>p>>e;
			if(mp[p].first<e){
				mp[p].first=e;
                mp[p].second=1;
			}else if(mp[p].first==e)mp[p].second++;
			bi[i].push_back({p,e});
		}
	}
	int cnt=0;
	for(int i=1;i<=n;i++){
		for(auto s:bi[i]){
			if(mp[s.first].first==s.second&&mp[s.first].second==1){
				cnt++;
				break;
			}
		}
	}
	cout<<min(n,cnt+1);
	return 0;
}
//维护没个质因子的最大次数
//如果一个数里面有一个质因子的次数在所有中最大（且唯一，赛时这里理解错了），那变1就会改变
//否则不会
```
::::

---

### 题解 7：题解：AT_abc259_e [ABC259E] LCM on Whiteboard

- 作者：kgai（UID 1843790）
- 发布时间：2026-05-23 13:27
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/9uaiqh6n

# [AT_abc259_e](https://www.luogu.com.cn/problem/AT_abc259_e) 题解
## 解法

我们都知道，最小公倍数某个质因子的次数是所有数中该质因子最大的次数。因此，如果希望最小公倍数中某个质因子的次数出现变化，我们就要将包含最大次数的该质因子的那个数“踢出去”。但是注意，如果有两个数都取到了这个最大的次数，那么就没有办法只“踢”一个数就使得次数变化了。

所以，我们直接记录最大的次数和取到最大次数的数的编号。特别地，若有多个数取到了这个最大次数，那么就记为 $0$，代表无法使最小公倍数这个质因子的次数发生变化。

最后用一个 `unordered_set` 记录能够使得质因子次数产生变化的所有编号，并最后输出元素个数即可。

……吗？事实上，如果这个 `unordered_set` 的大小比 $N$ 小，那就代表着存在数使得所有次数都没有变化，也就是删除后还是原来的最小公倍数。此时“原来的最小公倍数”也是答案的一员。

## 代码

“怎么，想抄题解吗？”

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=2e5+10;
unordered_map<int, int>mp;//素数及其编号（按照先来后到编号）
unordered_set<int>res;//存答案
int idx;//已经输入了几个不同的素数
int mxe[N];//所有数中编号为 i 的素数因子的最大次数
int getmx[N];//编号为 i 的素数因子在第几个数中次数是最大的（如果有多个能取到，则为 0）
signed main()
{
//	freopen("LCM.in", "r", stdin);
//	freopen("LCM.out", "w", stdout);
	int n;
	cin >>n;
	for(int i=1; i<=n; i++){
		int m, p, e, pid/*当前素数的编号*/;
		cin >>m;
		while(m--){
			cin >>p >>e;
			if(mp[p] == 0) pid = mp[p] = ++idx;//分配编号
			else pid = mp[p];
			if(mxe[pid] < e) mxe[pid] = e, getmx[pid] = i;
			else if(mxe[pid] == e) getmx[pid] = 0;
		}
	}
	for(int i=1; i<=idx; i++)//把能够使得最小公倍数发生不同变化的数存起来
		if(getmx[i])
			res.insert(getmx[i]);
	int ans = res.size();
	if(ans < n) cout <<++ans <<endl;//如果 ans 比 n 小，那么就意味着存在改为一后公倍数仍然不变的数，此时修改前的公倍数将也是一个答案
	else cout <<ans <<endl;
	return 0;
}
```

---

### 题解 8：AT_abc259_e [ABC259E] LCM on Whiteboard

- 作者：Segment_Fenwick_Tree（UID 1827642）
- 发布时间：2026-04-29 15:19
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/o5fowli7

# 题目大意

题目描述的很清晰，就是给你一堆数，求去掉每个数之后剩余数的最小公倍数的数种类。

# 解题思路

题目已经把每种数分解了，考虑从这里入手。

考虑一个问题，如果说 $a_i$ 中包含一种素数 $p_i$ 被分解了 $c_i$ 次，那么删掉 $a_i$ 会对这种数产生什么影响。

很明显有两种情况。

第一种是删除会影响最小公倍数，也就是 $c_i$ 是所有 $p$ 相同的数对中 $c$ 最大的且唯一最大的那一个，而删除它会导致最小公倍数中 $p_i$ 这一项所对应的 $c$ 变成次大的。

而不满足上面条件的，不影响。

现在很关键的点来了。

结论：如果有两个数产生了相同的最小公倍数，那么所产生的最小公倍数就是不删除任何一个数的
最小公倍数。

证明：如果不是不删除任何一个数的
最小公倍数。那么肯定存在一个 $p_i$ 使得这两个数的 $c_i$ 都是唯一最大值，但是唯一最大值不可能有两个。

具体就是如果一个数存在一个 $p_i$ 使得这两个数的 $c_i$ 都是唯一最大值。那么将答案计算，否则如果不删除任何一个数的
最小公倍数这个值在之前没出现过，答案也计算。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define pii pair<ll,ll>
#define dgd priority_queue<int>
#define xgd priority_queue<int,vecotr<int>,greater<int> >
#define rep(i,a,b) for(int i=(a);i<=(b);i++)
#define per(i,a,b) for(int i=(a);i>=(b);i--)
#define nl cout << "\n"
const int INF=1e9;
const ll Inf=4e18;
const int abc=26;
const double pi=3.1415926;
int read(){
    int x=0,f=1;char c=getchar();
    while(c<'0'||c>'9'){if(c=='-') f=-1;c=getchar();}
    while(c>='0'&&c<='9'){x=x*10+c-48;c=getchar();}
    return x*f;
}
const int maxn=2e5+10;
ll n,m[maxn],cnt;
ll u,v,tp,flag,b[maxn],top,cc[maxn];
map<ll,ll> mp,ct;
vector<ll> p[maxn],c[maxn];
map<ll,vector<ll> > k;
void solve(){
	cin >> n;
	for(int i=1;i<=n;i++){
		cin >> m[i];
		for(int j=1;j<=m[i];j++){
			cin >> u >> v;
			p[i].push_back(u);
			c[i].push_back(v);
			k[u].push_back(v);
			b[++tp]=u;
		}
	}
	sort(b+1,b+tp+1);
	for(int i=1;i<=tp;i++){
		if(b[i]!=b[i-1]) cc[++top]=b[i];
	}
	for(int i=1;i<=top;i++){
		mp[cc[i]]=i;
		sort(k[cc[i]].begin(),k[cc[i]].end());
	}
	for(int i=1;i<=n;i++){
		ll f=0;
		for(int j=0;j<m[i];j++){
			ll w=k[p[i][j]].size();
			if(w==1){
				f=1;
			}else if(c[i][j]==k[p[i][j]][w-1] && k[p[i][j]][w-2]!=k[p[i][j]][w-1]){
				f=1;
			}
		}
		if(f==1) cnt++;
		else{
			cnt+=(flag==0);
			flag=1;
		}
	}
	cout << cnt;
    cout << "\n";
    return;
}
int main(){
    ios::sync_with_stdio(false);
    cout.tie(0),cin.tie(0);
    int t=1;
    while(t--) solve();
    return 0;
}
```

---

### 题解 9：题解：AT_abc259_e [ABC259E] LCM on Whiteboard

- 作者：LastKismet（UID 911438）
- 发布时间：2024-09-02 13:48
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xkai42r9

# 题目链接
[ABC259E](https://atcoder.jp/contests/abc259/tasks/abc259_e)

[LG-ATabc259e](https://www.luogu.com.cn/problem/AT_abc259_e)

# 思路
首先我们了解一个最小公倍数的性质：

> 对于任意个数，其最小公倍数就是他们中每一种质因数的最大次数的乘积。
>
> $\text{e.g.}$ 对于 $15$、$21$ 和 $9$，它们的最小公倍数可以表示成 $7^1×5^1×3^2$，即 $315$。
>
> 这三个数中，$7^1$ 是由 $21$ 给出的，$5^1$ 由 $15$ 给出。
>
> **三个数中都含有 $3$ 这个质因子，但在 $9$ 中，质因子的次数最大为 $2$，因此就在 $9$ 取 $3^2$ 计算最大公倍数。**

因此，我们可以得出，**几个数的最大公倍数，只和这些数的所有质因子的最大次数项有关**。

下面，我将称呼更改之后会影响最大公倍数的数为*关键数*。

对于每一个数，我们只需要明白这个数中是否存在有**次数最大的**质因子项，就可以分辨出这个数是否是*关键数*了。

但题目要求的是**所有可能的最大公倍数个数**，怎么办？

首先介绍一个特别简单的性质：

> 质因子不同的数不同。

假设次数最大的质因子项只有一个，那么它所对应的*关键数*也就只有一个，那么更改每一个*关键数*，都会更改不同的质因子项，最后产生的最大公倍数也就各不相同，这种情况下直接输出*关键数*个数即可。

这里就有一个坑点——**次数最大的质因子项可能不止一个！！**

那么我们考虑这种情况，就会发现，**由于一次只能删一个项，所以这两个质因子项至少会留一个下来**，对最终的结果并不会产生影响。因此，这种情况下，**这两个数都不是*关键数***。

这样，我们就考虑完了所有情况……了吗？

这还有一个坑点：**有可能存在更改后最大公倍数和原来相同的情况。**

很明显，我们先前计算的*关键数*个数中并不包括这一种情况。另外，由于可能每一个数都是关键数，这一种情况不一定存在。

所以，在求*关键数*的时候，顺便看一下有没有非关键数，如果没有，最后结果 $+1$ 即可。

# 解法
对于每一个数，我们都遍历它的每一个质因子项 *（这可以和输入同时进行）*，如果它的某个质因子项大于当前的最大次数项，就更新这个质因子对应的最大次数，同时更新这个质因子最大次数的项数为 $1$。

如果如果它的某个质因子项等于当前的最大次数项，把项数 $+1$。

另外的，我们记录一下每个质因子最大次数项对应的是哪一个数，这是因为存在**多个最大次数项都对应了同一个*关键数***的情况。

为了解决上述情况，我们最后统计的时候只需要统计所有**对应了最大次数项**的数即可。

> 具体地，我们可以在最后统计前遍历所有质因子项，开一个统计*关键数*对应了最大项个数的数组，将每个质因子对应的*关键数*的对应最大项个数 $+1$，最后统计时统计对应最大次数项质因子 $>0$ 的所有*关键数*个数。

但我们还没有解决一个问题：**是否存在非关键数**。

这个方法其实很多，我使用的是在更新最高次数质因子项的时候实时更新每个数对应的最大次数项个数，最后没有对应数的就是非关键数。

特殊的，**当存在多个最高次数质因子项时，应该将第一个出现的质因子项的对应数 $-1$**，因为这时候这个质因子不对应任何关键字（也就是这个质因子不会改变最大公倍数）。

最后，因为质数的范围很大，直接开计数数组不太现实，使用 `map` 储存即可。

# 代码
```cpp
#include<bits/stdc++.h>
using namespace std;

const int N=2e5+5;

int n;
int m[N];
int p,e;
int pmxt[N];

map<int,int> maxt;
map<int,int> maxi;
map<int,int> maxn;
map<int,int> itim;

int main(){
	cin>>n;
	for(int i=1;i<=n;i++){
		cin>>m[i];
		for(int j=1;j<=m[i];j++){
			cin>>p>>e;
			if(e>maxt[p]){
				maxt[p]=e;
				pmxt[maxi[p]]--;
				maxi[p]=i;
				maxn[p]=1;
				pmxt[i]++;
			}
			else if(e==maxt[p]){
				maxn[p]++;
				pmxt[maxi[p]]--;
			}
		}
	}
	for(auto iter:maxi)if(maxn[iter.first]==1)itim[iter.second]++;
	int ans=itim.size();
	for(int i=1;i<=n;i++){
		if(!pmxt[i]){
			ans++;
			break;
		}
	}
	cout<<ans;
	return 0;
} 
```

---

### 题解 10：题解：AT_abc259_e [ABC259E] LCM on Whiteboard

- 作者：__LUG__（UID 1259915）
- 发布时间：2024-09-17 21:21
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/iwtzsghe

对于本题的数据范围，大家可能难以下手。

我们可以向一件事，在将这 $N$ 个数的最小公倍数分解质因数后，每个数分解质因数里面的素因子都会出现。那它的次数是这 $N$ 个数里面相应的素因子的次数的最大值。

我们把一个数变为 $1$ 对于最小公倍数的影响，如果他这个质因数 $p_{i,m_i}^{e_i,m_i}$ 他在这 $N$ 个数的分解质因数中出现或某个质因数跟它底数相同，次数比它大或等于，那么把它删去没有任何影响。否则把它变成 $1$ 最小公倍数一定会改变。

我们要记每个相同底数次方的最大值和次大值。但是数字太大了，所以我们要用 **map** 来记可以方便一些。

那为什么要记呢？因为找到相同底数次方的最大值后，把它变成 $1$， $\operatorname{LCM}$ 的取值就会多一种。

时间复杂度其实是 $\mathcal O(\sum m_i \log \sum m_i)$。用 **map** 更新最大值和次大值的时间复杂度是 $\mathcal O( \log \sum m_i)$。所以上面的时间复杂度要乘个 $ \log \sum m_i$。如果你不想乘 $ \log \sum m_i$，你可以用哈希或其他算法，这里就不用哈希了。

[AC记录](https://www.luogu.com.cn/paste/zc1qp5si)
```cpp
#include <bits/stdc++.h>
using namespace std;
struct Node{
	int p,v;
	Node(int ps,int vs){
		p=ps,v=vs;
	}
};
int n;
vector<Node> a[200001];
map<int,pair<int,int>> c;
int main(){
	scanf("%d",&n);
	for(int i=1;i<=n;i++){
		int m;
		scanf("%d",&m);
		for(int j=1;j<=m;j++){
			int x,y;
			scanf("%d%d",&x,&y);
			a[i].push_back(Node(x,y));
			if(y>c[x].first)c[x].second=c[x].first,c[x].first=y;
			else if(y>c[x].second)c[x].second=y;
		}
	}
	int ans=0;bool ok=false;
	for(int i=1;i<=n;i++){
		bool z=false;
		for(auto j:a[i])
			if(j.v==c[j.p].first&&j.v!=c[j.p].second){
				++ans,z=true;
				break;
			}
		if(!z)ok=true;
	}
	if(ok)++ans;
	printf("%d\n",ans);
}
```

---

### 题解 11：题解：AT_abc259_e [ABC259E] LCM on Whiteboard

- 作者：Glorious_zh（UID 1414304）
- 发布时间：2026-02-19 14:42
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ee24057g

# 题意
因为将一个数变为一，它在计算 $\operatorname{lcm}$ 时就没有影响了，故我们可以把它当作不存在。  


**故题意为**：  
在 $N$ 个正整数中每次去掉一个求 $\operatorname{lcm}$，问可以得到多少个不同的 $\operatorname{lcm}$。
# 思路
既然每次都只去掉一个，我们不妨先从 $N$ 个数入手。  

题目很友好的将所有数都给出分解质因数的题目，不难联想到，用一个二元组存下 $N$ 个数分解质因数形式中存在的各底数及 $N$ 个数中其对应最高次幂。

再考虑去掉一个数对 $\operatorname{lcm}$ 的影响，也就是其各个质因数的最高指数可能有变化。 

变化成了多少呢？ 

不难发现，当这个质因数指数非 $N$ 个数中最大时没有任何影响，反之，指数会降低到 $N$ 个数中的第二大。  
如此，可以想到再用一个二元组记录底数的第二大指数。  

**以上都可以预处理。**  

接下来，遍历每一个去掉的数。  
对于每一个去掉的数，遍历其质因数与对应指数，看看去掉这个数对 $\operatorname{lcm}$ 是否有影响，若有影响，则必定产生一个新的 $\operatorname{lcm}$，此时答案加一。
反之则无事发生。

但是，不要忘了，即便没有影响，原先的 $\operatorname{lcm}$ 也需算在答案中，因此，**不要忘记在第一个无影响的数出现时也让答案加一。**

最后输出答案即可。
# 实现
对于二元组，使用 `map` 即可。  
由于只考虑影响，不考虑实际值，因此不用实际计算 $\operatorname{lcm}$。
考虑到各个底数指数后面还要用，可以用 `vector` 存储。
# AC code
```c++
#include<bits/stdc++.h>
#define LL long long
using namespace std;
int n;
vector<pair<int,int>> v[200005]; 
bool vis[200005];
map<LL,LL> m1,m2;
int main()
{
    cin >> n;
    for(int i=1;i<=n;i++){ //预处理第一第二大指数
        int m;
        cin >> m;
        for(int j=1;j<=m;j++){
            int p,e;
            cin >> p >> e;
            v[i].push_back({p,e});
            if(!m1.count(p) || m1[p] < e){
                m2[p] = m1[p];
                m1[p] = e;
            } else if(!m2.count(p) || m2[p] < e)
                m2[p] = e;
        }
    }
    int ans = 0;
    bool b = false;
    for(int i=1;i<=n;i++){
        bool flag = false;
        for(auto j: v[i]){
            int a = j.first,b = j.second;
            if(m1[a] == b && m2[a] != b){ //判断影响
                flag = true;
                ans++;
                break;
            }
            
        }
        if(!flag && !b){ //特判
            ans++;
            b = true;
        }
    }
    cout << ans;
    return 0;
}
```

---

### 题解 12：题解：AT_abc259_e [ABC259E] LCM on Whiteboard

- 作者：Meickol（UID 729895）
- 发布时间：2024-10-19 16:14
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/t3vkzagm

一道挺简单易想的数论题。

因为若干数的最小公倍数是由这些数中每个数唯一分解出的每个质因数的最大次幂全部连乘起来得到。

因而将其中一个数的值变为 $1$，等价于将这个数删去。

考虑什么情况下删除某一个数会对整个序列的最小公倍数造成影响，显然当这个数会作为序列中某个质因数的唯一最大次幂时，删去这个数会对整个序列的最小公倍数造成影响。



因而首先可以给输入的这 $1 \sim N$ 这些数都处理一下，看看这些数是不是对应着序列中的唯一最大质因数次幂。

如果某个数是这样的话，那么这个数被删去后一定会给答案贡献 $1$。

但若该数的质因子含有最大次幂，而这个质因子的最大次幂并不只是这第 $i$ 个数有，那么不对答案产生贡献。



因为题目保证了给定的质因数不会超过 $2 \times 10^5$ 个，我们可以考虑直接对这些质因数进行统计处理。

考虑使用一个 `std::map` 容器来建立一个键值对。将质因数作为键，值则使用一个自定义结构体。

下方为对该结构体的定义：

```cpp
struct node{
    int e,pos,cnt; //e表示最该质因数大次幂的大小，pos表示对应数位置，cnt表示该质因数最大次幂出现次数
};
```

$e$ 表示该质因数最大次幂的值，$pos$ 表示最大次幂是由哪个数贡献的，$cnt$ 表示该质因数最大次幂出现次数。

首先我们在输入完 $n$ 个数分解的结果时，将每个数分解出的质因数的最大次幂统计起来。

我们定义的这个结构体用于维护质因数对应的最大次幂值，以及该质因数最大次幂出现了多少次且是由哪个数贡献而来。



最后留意，因为答案要求 “删去” 其中某一个数，最小公倍数共有多少种可能，而序列本身是具有一个最小公倍数的，也就是说如果我们删去的那一个数不会影响整个序列原来的最小公倍数，那么也算一种情况。



```cpp
#define rep(x,y,z) for(int x=y;x<=z;x++)
const int N=2e5+5;
int n;
struct node{
	int e,pos,cnt;
};
unordered_map<int,node> mp;
bool flag[N];
void solve(){
	cin>>n;
	rep(i,1,n){
		int m;
		cin>>m;
		while(m--){
			int a,b;
			cin>>a>>b;
			if(b>mp[a].e){
				mp[a]={b,i,1};
			}
			else if(b==mp[a].e) mp[a].cnt++;
		}
	}
	for(auto x:mp){
		int pos=x.second.pos,cnt=x.second.cnt;
		if(cnt<=1) flag[pos]=1; //某个质因数若存在唯一最大次幂，标记这个最大次幂对应是第几个数贡献的
	}
	int ans=0;
	bool pflag=false;
	rep(i,1,n){
		if(flag[i]) ans++;
		else pflag=1; //存在删除其中一个数但不改变序列原本的最小公倍数的情况
	}
	cout<<ans+pflag;
}
```

---

### 题解 13：题解：AT_abc259_e [ABC259E] LCM on Whiteboard

- 作者：Elairin176（UID 592238）
- 发布时间：2024-08-23 11:04
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/n1wzlufk

[传送门](https://www.luogu.com.cn/problem/AT_abc259_e)    
来一发哈希题解。   
## 题意
给定 $n$ 个数（以质因数分解的形式给出），每次将其中一项的值改成 $1$，求其最小公倍数。对 $i\in[1,n]$ 分别执行操作（相互独立），求不同的最小公倍数数量。   
## 解法
注意到最小公倍数实际上是在求相同底数下指数的最大值，故我们可以对最小公倍数分解质因数后的指数进行哈希，我这里采用将底数和指数相乘再求和的形式。   
故我们可以对相同的底数维护其指数的最大值和次大值，对某一位修改为 $1$ 时将相应取到最大值的底数修改为次大值即可。     
最后只需要求出有多少不同的哈希值，用 set 实现即可。    
时间复杂度 $O(n\log n+\sum m_i)$。     
Code：  

```cpp
//luogu paste jo5j6ogx
cst ll p=1e11+9;
cst int N=2e5;
int n;
umap<int,int>mp[N+10],mx,mx2;
ll now;
set<ll>st;
int main(void){
	ios::sync_with_stdio(false);cin.tie(0);cout.tie(0);
	n=read<int>();
	for(int i=1;i<=n;i++){
		int m=read<int>();
		while(m--){
			int x=read<int>(),k=read<int>();
			mp[i][x]=k;
			if(k>mx[x]){
				mx2[x]=mx[x];
				mx[x]=k;
			}else mx2[x]=_max<int>(mx2[x],k);
		}
	}
	for(auto [x,y]:mx) now=madd(now,1ll*x*y%p,p);
	for(int i=1;i<=n;i++){
		ll t=now;
		for(auto [x,y]:mp[i]){
			if(y==mx[x]){
				t=msub(t,1ll*x*y%p,p);
				t=madd(t,1ll*mx2[x]*x%p,p);
			}
		}
		st.insert(t);
	}
	write((int)st.size());
	ret 0;
}
```

---

