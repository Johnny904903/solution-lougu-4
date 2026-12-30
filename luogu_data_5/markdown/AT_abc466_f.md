# AT_abc466_f [ABC466F] Many Mod Calculation

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP, 二分, 记忆化搜索
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc466_f

## 题目描述

给定整数 $N$，$X$，以及一个长度为 $N$ 的正整数序列 $A = (A_1, A_2, \ldots, A_N)$。

对于非负整数 $x$，定义函数 $f(x) = (\ldots((x \bmod A_1) \bmod A_2) \ldots ) \bmod A_N$。

请你计算在 $1$ 到 $X$ 之间（含两端）的整数 $x$ 中，有多少个满足 $f(x) = 0$ 的 $x$。

输入包含 $T$ 组测试数据，请分别输出每组的答案。

## 输入格式

输入由标准输入给出，格式如下：

> $T$  
> $\text{case}_1$  
> $\text{case}_2$  
> $\vdots$  
> $\text{case}_T$

每组测试数据格式如下：

> $N$  $X$  $A_1$  $A_2$  $\ldots$  $A_N$

## 输出格式

按顺序输出每组测试数据的答案，每行一个答案。

## 样例

### 样例输入 #1

```text
4
3 7
5 2 3
9 31415
9 9 8 2 4 4 3 5 3
1 1000000000000000000
1
9 20260405
3141 5926 5358 9793 2384 6264 3383 2795 288
```

### 样例输出 #1

```text
4
17452
1000000000000000000
77403
```

## 提示

### 样例说明 1

以第一组测试数据为例。

例如，当 $x=7$ 时，有 $f(7) = (((7 \bmod 5) \bmod 2)\bmod 3) = (2 \bmod 2)\bmod 3 = 0 \bmod 3 = 0$。

在 $1$ 到 $7$ 之间，有四个整数 $x$ 满足 $f(x)=0$，分别是 $x=2,4,5,7$。

### 数据范围

- $1\le T\le 2\times 10^5$
- $1\le N\le 2\times 10^5$
- 所有测试数据的 $N$ 之和不超过 $2\times 10^5$
- $1\le X\le 10^{18}$
- $1\le A_i\le 10^{18}$
- 所有输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 19 篇，已抓取 19 篇）

### 题解 1：题解：AT_abc466_f [ABC466F] Many Mod Calculation

- 作者：xz001（UID 674967）
- 发布时间：2026-07-13 21:59
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/et3rt002

颇具文案性质的解析。

我们把区间扩到 $[0,X]$，到时候减去一就行了。

显然一开始值域只有一段 $[0,X]$，每次取模会将 $\ge a_i$ 的段 $[0,x]$ 劈成 $\left \lfloor \frac{x}{a_i} \right \rfloor $ 个 $[0,a_i-1]$ 和一个 $[0,x\bmod a_i]$，我们将相同的段合并，用 ```map``` 维护，每次暴力取模即可，复杂度分析就是每次会将最大的一部分合并，这个均摊复杂度正确，并且产生的 $x\bmod a_i$ 必然会减小至少一半，所以每个段产生其他的段的数量不可能大于 $\log X$，所以复杂度 $O(Tn\log n\log X)$，常数小跑不满，实测不到 100ms。

代码：

```cpp
#include <bits/stdc++.h>

#define int long long

using namespace std;

const int N = 1e6 + 5;

int T, n, x, a[N];

void solve() {
	cin >> n >> x;
	for (int i = 1; i <= n; ++ i ) cin >> a[i];
	map <int, int> cnt;
	++ cnt[x];
	for (int i = 1; i <= n; ++ i ) {
		while (cnt.rbegin()->first >= a[i]) {
			pair <int, int> tmp = *cnt.rbegin();
			cnt.erase(tmp.first);
			cnt[a[i] - 1] += tmp.second * (tmp.first / a[i]);
			cnt[tmp.first % a[i]] += tmp.second;
		}
	}
	int sum = 0;
	for (auto i : cnt) sum += i.second;
	cout << sum - 1 << '\n';
	return;
}

signed main() {
	ios :: sync_with_stdio(0), cin.tie(0), cout.tie(0);
	
	cin >> T;
	while (T -- ) solve();
	
	return 0;
}
```

---

### 题解 2：ABC466F

- 作者：Pure_ManaWing（UID 1073476）
- 发布时间：2026-07-12 12:18
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/isizv5wx

也许更好的阅读体验：[个人博客](https://www.cnblogs.com/DailyLight/p/21404273)。

分享一种比较小众的做法。

::::warning[闲话]{open}
第二次场切 F！！！而且这次瞪了 eps 秒就看出结论了。

![](https://cdn.luogu.com.cn/upload/image_hosting/g5ionvof.png)
::::

观察题目可知，如果 $A_i\le A_{i+1}$，则 $X\bmod A_i=(X\bmod A_i)\bmod A_{i+1}$。所以我们可以把 $A_{i-1}\le A_i$ 的 $A_i$ 删去，使得数组 $A$ 单调递减。下文中的数组 $B$ 是已筛除后的数组 $A$。

发现这个式子没啥性质，尝试 dp。

设 $F_i(x)$ 表示前 $i-1$ 步执行完后得到的余数为 $v$，接下来依次模 $B_i,B_{i+1},...,B_k$，得到余数为 $0$，对于区间 $[0,x]$ 之内的 $v$ 数量。

我们最后需要求 $F_1(N)-1$。

如何去转移这个东西呢？以 $F_i(x)$ 为例，如果 $x\ge B_i$，那么 $x=q\times B_i+r$ 且 $0\le r<B_i$。

定 $0\le t<q$，区间 $[tB_i,(t+1)B_i-1]$ 一定是模 $B_i$ 后把余数全取了一遍的，所以单个区间的贡献是 $F_{i+1}(B_i-1)$。所有区间的贡献即 $q\times F_{i+1}(B_i-1)$。

对于剩下的区间 $[tq,tq+r]$ 模 $B_i$ 后一定是取完了 $0$ 到 $r$ 的余数，所以贡献是 $F_{i+1}(r)$。

如果 $x<B_i$ 怎么办呢？直接扔给下一个模数即可，因为本身就是结果了。

综上，我们可以得到转移方程：

$$F_i(x)=\begin{cases}
  q\times F_{i+1}(B_i-1)+F_{i+1}(r)&x\ge B_i\\
  F_{i+1}(x)&x<B_i
\end{cases}
$$

其中 $q=\lfloor\frac{x}{B_i}\rfloor,r=x\bmod B_i$。

边界处理：当我们 $i=M+1$ 时（所有数都取模过了），只有为 $0$，才是合法的。

$$F_{m+1}(x)=\begin{cases}
  1&x=0\\
  0&x>0
\end{cases}$$

这个算法的时间复杂度是 $O(NX)$，无法通过。接下来这题最神的一个地方来了。

把转移方程看作一棵树，应当是这样子：

![](https://cdn.luogu.com.cn/upload/image_hosting/ar6tn7g7.png)

我们发现只有右边的 $F_{i+1}(r)$ 是动态变化的，左边无论 $q$ 是多少，都要乘 $F_{i+1}(B_i-1)$。我们设 $C_i=F_{i+1}(B_i-1)$，那么从 $F_1(N)$ 往下走的 dp 方程就变成了递推。跟虚树是一个道理：不用的就滚蛋。

考虑倒着处理 $C_i$。每个 $C_i$ 都跟求 $F_1(N)$ 是一样的，在一条链上往下递推。如果模数大于 $X$，可以跳过。单个 $C_i$ 的时间复杂度 $O(\log M \log X)$。

难点在如何证明时间复杂度是正确的。

::::success[处理单个 $C_i$ 的代码]
```cpp
int val=b[i]-1,pos=i+1,res=0;
if(val<mb){res=1;}
else{
    while(pos<=m){
        if(val<mb){res++;break;}
        int k;
        if(b[pos]<=val)k=pos;
        else{
            int l=pos,r=m,ans=m+1;
            while(l<=r){
                int mid=(l+r)>>1;
                if(b[mid]<=val){ans=mid;r=mid-1;}
                else l=mid+1;
            }
            k=ans;
            if(k==m+1)break;
        }
        int q=val/b[k];
        res+=q*v[k];
        val%=b[k];
        if(!val){res++;break;}
        pos=k+1;
    }
    if(val>0 && pos>m)res++;
}
v[i]=res;
```
::::

我们发现往下处理的时候，$r=X\bmod (B_i-1)$，至少变得比 $X$ 的一半还小，所以外层循环的复杂度在 $O(\log X)$ 级别。内层循环是一个二分，复杂度在 $O(\log M)$ 级别。

对于 $N$ 个 $C_i$ 我们需要分别处理，预处理的总时间复杂度是 $O(N\log N\log X)$。

最后求 $F_1(N)$ 一个道理。

> 都看到这里了，还不点赞。
>
> 那还是人吗？

::::success[正确代码]
```cpp
//#pragma GCC optimize("O3")
//#pragma GCC optimize("O2")
#include<bits/stdc++.h>
#define int long long
#define pb push_back
#define is insert
#define fr(i,a,b) for(int i=(a);i<=(b);i++)
#define rf(i,a,b) for(int i=(a);i>=(b);i--)
#define prq priority_queue
#define gYES cout << "YES\n"
#define gNO cout << "NO\n"
#define gYes cout << "Yes\n"
#define gNo cout << "No\n"
const int MOD=1000000007;
const int Mod=998244353;
const int N=2e5+5;
using namespace std;
int max(int ax,int ay){return ax>ay?ax:ay;}
int min(int ax,int ay){return ax<ay?ax:ay;}
int abss(int ax){return max(ax,-ax);}
void fastIO(){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
}
int a[N],b[N],v[N],n,x,m=1;
void solve(){
	cin>>n>>x;
	fr(i,1,n)cin>>a[i];            
	b[1]=a[1];            
	fr(i,2,n)if(a[i]<b[m])b[++m]=a[i]; 
	int mb=b[m]; v[m]=1;           
	rf(i,m-1,1){                      
	    int val=b[i]-1,pos=i+1,res=0;
	    if(val<mb){res=1;}
	    else{
	        while(pos<=m){            
	            if(val<mb){res++;break;}
	            int k;
	            if(b[pos]<=val)k=pos;
	            else{
	                int l=pos,r=m,ans=m+1;  
	                while(l<=r){
	                    int mid=(l+r)>>1;
	                    if(b[mid]<=val){ans=mid;r=mid-1;}
	                    else l=mid+1;
	                }
	                k=ans;
	                if(k==m+1)break;        
	            }
	            int q=val/b[k];
	            res+=q*v[k];
	            val%=b[k];
	            if(!val){res++;break;}
	            pos=k+1;
	        }
	        if(val>0 && pos>m)res++;      
	    }
	    v[i]=res;
	}
	int c=x,ans=0;
	fr(i,1,m){                       
	    if(c<b[i])continue;
        int q=c/b[i];
        ans+=q*v[i];
        c%=b[i];
    }
    cout<<ans;
    //以下为清空
    m=1;
    cout << "\n";
}
signed main(){
    fastIO();
    int t;cin>>t;
    while(t--){
        solve();
    }
    return 0;
}
```
::::

---

### 题解 3：题解：AT_abc466_f [ABC466F] Many Mod Calculation

- 作者：Shellchen（UID 935896）
- 发布时间：2026-07-14 08:25
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/8wouto46

2026/11/24 upd：时间复杂度写错了，已经修正。 

---

这题应该是用的处理嵌套取模的一个比较好用的方法了，但是我之前并没有听过，场上想的。

首先，这个序列可以化为单调递减的，因为取模了一个小数再取模大数就没有意义了。

我们设 $f_i$ 表示：第 $i$ 步取模完成后，剩下的可能的数中有多少个数模到最后是 $0$。特别地，令 $A_0=X+1$，则 $f_0-1$ 就是答案（因为要去除 $0$ 本身）。

我们分情况讨论这个区间内的数。设 $t=A_{i+1}\lfloor\frac{A_i}{A_{i+1}}\rfloor$，即不大于 $A_i$ 的最大 $A_{i+1}$ 的倍数。

- 对于 $[0,t)$ 中的数：容易发现取模 $A_{i+1}$ 后就是 $\lfloor\frac{A_i}{A_{i+1}}\rfloor$ 组完整的 $[0,A_{i+1})$ 中的数，所以这部分的贡献是 $\lfloor\frac{A_i}{A_{i+1}}\rfloor f_{i+1}$。
- 对于 $[t,A_i)$ 中的数：这部分取模 $A_{i+1}$ 之后相当于 $[0,A_i-t)$，即 $[0,A_i \bmod A_{i+1})$。这时，二分找到后面第一个小于 $A_i \bmod A_{i+1}$ 的数，将其作为 $i+1$，这个运算结果作为 $A_i$ 重复上述过程即可。（注意不是把任何一个 $A_i$ 更新为这个数）

容易发现，一个数最多经过 $\log V$ 次改变其大小的取模，所以上述做法的时间复杂度是 $O(\log V)$ 的。每个数都要进行一次来求 $f_i$，加上二分的 $\log n$ 就是 $O(n\log n\log V)$。

:::info[取模 $\log V$ 次的证明 ~~（不是广为人知的吗）~~]
设取模前的数为 $x$，模数为 $m$。

- 若 $m>\frac x2$，则 $x \bmod m=x-m<\frac x2$。
- 若 $m \le \frac x2$，则 $x \bmod m<m\le\frac x2$。

因此，每次改变数值的取模至少将原数减少一半，最多 $\log V$ 次。
:::
:::success[code]
```
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define fi first
#define se second
#define pii pair<int,int>
#define lowbit(x) ((x)&(-(x)))
#define popc(x) __builtin_popcountll(x)
#define ctz(x) __builtin_ctzll(x)
#define clz(x) __builtin_clzll(x)
#define double long double
#define sqrt(x) sqrtl(x)
#define cbrt(x) cbrtl(x)
#define pow(x,y) powl(x,y)
#define vct basic_string
const int N=3e5+10,mod=998244353;
int a[N],b[N],c[N];
void solve()
{
	int n,x;
	cin>>n>>x;
	for(int i=1;i<=n;i++) cin>>a[i];
	int s=0;
	b[0]=x+1;
	for(int i=1;i<=n;i++) if(a[i]<b[s]) b[++s]=a[i];
	fill(c,c+n+1,0);
	c[s]=1;
	for(int i=s-1;i>=0;i--)
	{
		int p=i,ub=b[i];
//		cout<<"BEGIN OF "<<i<<'\n';
		while(ub!=0)
		{
//			cout<<p<<' '<<ub<<'\n';
			if(p==s)
			{
				c[i]+=ub/b[p]+bool(ub%b[p]);
				break;
			}
			int t=ub/b[p+1],md=ub%b[p+1];
//			cout<<t<<' '<<md<<'\n'; 
			c[i]+=t*c[p+1];
			if(!md) break; 
			int np=upper_bound(b+1,b+s+1,md,greater<int>())-b-1;
//			cout<<np<<'\n';
			if(np==s)
			{
				c[i]++;
				break;
			}
			p=np,ub=md;
		}
//		cout<<c[i]<<'\n'; 
	}
	cout<<c[0]-1<<'\n';
}
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	int t;
	cin>>t;
	while(t--) solve(); 
	return 0;
}
```
:::

---

### 题解 4：题解：AT_abc466_f [ABC466F] Many Mod Calculation

- 作者：jy_ua（UID 1408311）
- 发布时间：2026-07-12 12:49
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/tnx2joeb

### 题目概述

给定序列 $A = \{ a_1, a_2, \dots, a_n \}$，求区间 $[1, x]$ 内有多少个整数 $k$ 满足 $(((k \bmod a_1) \bmod a_2) \dots \bmod a_n) = 0$。

### 初步思路

不妨先仅考虑 $[1, x] \bmod a_1$，我们很容易想到利用整除分块快速计算答案。

此时我们要扩展这个方法，使其能考虑到多次取模，于是我们剖析底层原理。

为了简化计算，我们可以先考虑区间 $[0,x]$。则进行 $[0, x] \bmod a_1$ 后会产生 $\lfloor \frac{x}{a_1} \rfloor$ 个完整的 $[0, a_1)$ 区间，每个区间都有一个取模后为 $0$ 的数（即左端点）来贡献答案；其次，在 $a_1 \nmid x$ 时会产生额外的一个区间 $[0, x \bmod a_1)$，也会贡献一个答案。

进而我们发现，对于每一个区间 $[0, t)$ 都会参与接下来的运算，即 $[0, t) \bmod a_i$，这同样是对区间整体取模，可以归约成上面的问题。自此我们初步的思路就成型了：对初始区间 $[0, x]$ 取模然后分割，分出来多个区间然后继续同样处理，最后每个区间都贡献了一个答案。

### 优化程序

如果每次分成两个区间，最后还是会超时，但由于区间不断取模缩小，我们完全可以去重。同时，如果一个模数 $a_i$ 大于等于一个区间的长度，运算后就不会产生任何的变化，可以忽略。于是我们可以用堆来储存区间，然后只运算长度超过 $a_i$ 的区间，同时手动去重以简化运算。

### 代码实现

实现的时候我们可以用 $t$ 代表区间 $[0,t)$，注意初始计算的是区间 $[0,x]$ 即 $[0, x+1)$，同时最后还要减去 $0$ 的贡献。
:::success[代码]
```cpp
#include <iostream>
#include <vector>
#include <algorithm>
#include <queue>
#include <utility>
#define LL long long
void solve()
{
	int n;
	LL x, ans = 0;
	std::cin >> n >> x;
	std::vector<LL> a(n);
	for (int i = 0; i < n; i++)
		std::cin >> a[i];

	std::priority_queue<std::pair<LL, LL>> p;
	p.push({x + 1, 1}); // 记录区间 [0, x + 1)，记得后面要减掉 0 的贡献
	for (LL m : a)
	{
		while (!p.empty() && p.top().first > m) // 如果模数 m 在区间内就分割区间
		{
			auto [val, cnt] = p.top();
			p.pop();

			while (!p.empty() && p.top().first == val) // 如果有重复的区间，累加次数并去重
			{
				cnt += p.top().second;
				p.pop();
			}
			p.push({m, val / m * cnt}); // 记录区间 [0, m) 和它的次数
			if (val % m != 0)			// 当 m 不整除 val 的时候，就要记录额外的区间 [0, val % m)
				p.push({val % m, cnt});
		}
	}

	while (!p.empty())
	{
		ans += p.top().second; // 累加每个区间的贡献
		p.pop();
	}
	ans--; // 减去一开始的 0 的贡献
	std::cout << ans << '\n';
	return;
}

int main()
{
	std::ios::sync_with_stdio(false);
	std::cin.tie(nullptr);
	int T;
	std::cin >> T;
	while (T--)
		solve();
	return 0;
}
```
:::

---

### 题解 5：题解：AT_abc466_f

- 作者：xingtiankai2023（UID 1217682）
- 发布时间：2026-07-12 10:29
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/omjl58a6

# 思路
如果前一个模数是 $A_i$，当前数为 $v$，当 $v < A_{i+1}$ 时，取模结果不变。因此我们可以将序列压缩成一个严格递减的序列 $B$：  
$$B_1 > B_2 > \dots > B_M$$
其中 $M \le N$，$B$ 由 $A$ 中所有**严格小于之前所有数**的元素构成。  
在递减序列 $B$ 上模拟 $f(x)$，每当 $v \ge B_i$ 时，有 $v \bmod B_i < v/2$。  
:::info[证明]
*  若 $B_i>v/2$，则 $v \operatorname{mod} B_i = v - B_i < v / 2$。
*  若 $B_i\le v/2$，则 $v\operatorname{mod} B_i < B_i= v / 2$。
:::
因此任何一个初始值最多经过 $O(\log X) \approx 60$ 次有效取模就会变为 $0$。  
设 $\operatorname{calc}(i,x)$ 为从 $B_i$ 开始模拟，初始值在 $[0, x]$ 内，最终结果为 $0$ 的个数。  
设 $Q = \lfloor \frac{x}{B_i}\rfloor,R = x\operatorname{mod}B_i$。  
则 $[0,x]$ 可以拆成：
*  **$Q$ 个完整周期**：$[0,B_i-1],[B_i,2B_i-1],...,[(Q-1)B_i,QB_i-1]$。
*  **$1$ 个不完整周期**：$[QB_i,QB_i+R]$。

故 $\operatorname{calc}(i,x) = Q\operatorname{calc}(i+1,B_i-1)+calc(k,R)$，其中 $k$ 为最小的满足 $B_k\le R$ 的位置，边界条件为 $\operatorname{calc}(n+1,x) = 1$。  
那么我们预处理每一个 $\operatorname{calc}(i+1,B_i-1)$ 即可。  
# 时间复杂度分析
预处理 $n$ 个数，每 $1$ 个数要经过 $\log x$ 个节点，每个节点里面要用 $\log n$ 的时间查询 $k$。总的时间复杂度 $O(n\log x\log n)$。
# 代码
```
#include<iostream>
#include<algorithm>
using namespace std;
#define int long long
#define inf 0x3f3f3f3f3f3f3f3f
int read() {
	int x=0,mp=1;char ch=getchar();
	while (ch<'0'||ch>'9'){if (ch=='-') mp=-1;ch=getchar();}
	while (ch>='0'&&ch<='9'){x=x*10+ch-48;ch=getchar();}
	return x*mp;
}
const int N = 2e5 + 10;
int T;
int n,x;
int a[N];
int f[N];
int calc(int i,int x) {
    if (x == 0) return 1;
    if (i > n) return 1;
    int ans = x / a[i] * f[i + 1];
    x %= a[i];
    i = lower_bound(a + i + 1,a + n + 1,x,[](int elem,int val) {return elem > val;}) - a;
    ans += calc(i,x);
    return ans;
}
signed main() {
    T = read();
    while (T--) {
        n = read(),x = read();
        for (int i = 1,j = inf; i <= n; i++) {
            a[i] = read();
            if (j <= a[i]) {
                i--,n--;
            }
            j = a[i];
        }
        f[n + 1] = 1;
        for (int i = n; i >= 2; i--) {
            f[i] = calc(i,a[i - 1] - 1);
        }
        cout << calc(1,x) - 1 << "\n";
    }
    return 0;
}
```

---

### 题解 6：AtCoder-abc466_f Many Mod Calculation 题解

- 作者：ReLU（UID 922019）
- 发布时间：2026-07-12 13:48
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/j7prc3yr

## Solution
考虑所有 $x = 0,1,\dots,X$ 依次对 $A_1,A_2,\dots,A_N$ 取模的过程。初始时这些数构成一个半开区间 $[0, X+1)$。第 $i$ 步对 $A_i$ 取模，会把当前每个区间 $[0,d)$ 分拆成：
- $\lfloor d/A_i\rfloor$ 个 $[0,A_i)$
- $1$ 个 $[0,d\bmod A_i)$（**若 $d\bmod A_i\neq 0$**）

我们可以维护所有区间并将右端点相同的区间合并。具体地，用一个 `map` 维护每个右端点 $d$ 对应的区间 $[0,d)$ 出现次数。然后直接按照上述过程模拟即可。

复杂度分析：第 $i$ 步中，对于区间 $[0,d)$ 取模 $A_i$ 时若 $d\ge A_i$ 则必有 $d\bmod A_i<d/2$。这一步还会产生 $[0,A_i)$ 区间。因此在整个过程中出现过的本质不同区间共有 $O(N\log X)$ 个，因此总时间复杂度 $O(N\log X\log N)$。

## Code
```cpp
#include <bits/stdc++.h>
#define rept(i,a,b) for(int i(a);i<=b;++i)
#define fi first
#define se second
#define int long long
using namespace std;
constexpr int N=2e5+5;
int n,x,a[N];
map<int,int,greater<int>> mp;
void solve(){
    cin>>n>>x;
    mp.clear();
    mp[x+1]=1;
    rept(i,1,n) cin>>a[i];
    rept(i,1,n){
        for(auto it=mp.begin();it!=mp.end();++it){
            if(it->fi<=a[i]) break;
            int q=it->fi/a[i],r=it->fi%a[i];
            mp[a[i]]+=q*it->se;
            if(r) mp[r]+=it->se;
        }
        while(mp.begin()->fi>a[i]) mp.erase(mp.begin());
    }
    int ans=0;
    for(auto it=mp.begin();it!=mp.end();++it){
        ans+=it->se;
    }
    cout<<ans-1<<'\n';
}
signed main(){
    int T;
    cin>>T;
    while(T--) solve();
    return 0;
}
```

---

### 题解 7：题解：AT_abc466_f [ABC466F] Many Mod Calculation

- 作者：ysw_2029（UID 1695715）
- 发布时间：2026-07-14 15:24
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/6i1ieqjj

省流：由于连续两场 abc 掉分导致快掉出蓝名所以害怕用小号打结果获得金 perf。

考虑维护一个桶 $mp$，$mp_i$ 表示对于所有的 $j(1\le j\le i)$，都有恰好 $mp_i$ 个数取模到当前位置后余数为 $j$。显然，最初 $mp_x$ 为 $1$，其余为 $0$。

对于每一个 $a_i$，考虑拿出桶中值不为零的最大的数，不妨设 $mp_p=q$ 且 $p\ge a_i$（如果 $p<a_i$ 的话就直接跳到 $a_{i+1}$ 即可）。

在区间 $[1,p]$ 中，显然有 $\lfloor\frac{p}{a_i}\rfloor$ 种数模 $a_i$ 为 $0$，而在这个桶中每种数又有 $q$ 个，因此这里的答案增加 $\lfloor\frac{p}{a_i}\rfloor\times q$。

统计完答案后我们需要将剩下的数放到前面去。如果有 $\lfloor\frac{p}{a_i}\rfloor$ 种数模 $a_i$ 为 $0$，那么在每一个这种数之前也一定有一种数模 $a_i$ 为 $1,2,\dots,a_i-1$。所以我们令 $mp_{a_i-1}\leftarrow\lfloor\frac{p}{a_i}\rfloor\times q$ 即可。考虑到还有余数，我们还要把余数的一小段也放到桶里，也就是 $mp_{p\bmod a_i}\leftarrow q$。

然后我们就做完了。实现比较简单，速度比较快，至少比老师写的神秘搜索快。

:::success[AC code]

```
#include<bits/stdc++.h>
#define int long long
using namespace std;
/*快读快写呢*/
const int N=200002;
int t,n,x,a[N],ans;
map<int,int>mp;
inline void work()
{
	n=read(),x=read(),ans=0,mp.clear();
	for(int i=1;i<=n;i=-~i)a[i]=read();
	mp[x]=1;
	for(int i=1;i<=n;i=-~i)
	{
		while(mp.rbegin()->first>=a[i])
		{
			int p=mp.rbegin()->first,q=mp.rbegin()->second;
			ans+=(p/a[i])*q;
			mp[a[i]-1]+=(p/a[i])*q;
			mp[p%a[i]]+=q;
			mp.erase(p);
		}
	}
	writen(ans);
}
signed main()
{
	t=read();
	while(t--)work();
	return 0;
}
```

:::

---

### 题解 8：AT_abc466_f 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2026-07-13 21:52
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/ejws6xo1

可恶，来晚了，d 和 e 的 tj 都没得写了。

只好写 f 的了。

但是为什么 c 的能写，难猜难猜。

---

首先发现 $a$ 中有一些值是没用的，在前面取模降低到比较低的范围内时，再对一个更高的值取模是，嗯，毫无意义的，完全不影响最终结果。因此我们把有用的 $a$ 值提取出来，存下来，为了方便还是取名为 $a$ 且长度为 $n$，但显然不是输入时的数据呢。

然后我们考虑贡献的过程。为了方便，将 $a$ 反序使其为单调递增。

首先最基本的，对于每个 $a_i$，一个合法的 $x$ 都可能“倒在”它脚下，也就是在前面漫长的磨炼中成为了一个 $a_i$ 的倍数并在这一轮被取模成 $0$。这条性质对所有 $a_i$ 都成立，包括 $a_1$ 和 $a_n$。

那么，我们就可以模拟这个过程了。具体来讲，你维护一个当前遍历到的位置 $x$ 和留下来的“区间”长度 $y$，那么就有两种情况，一种是在 $a_x$ 处倒下了，那要求的就是 $y$ 中有多少个 $a_x$，这个乘法算一下就行，然后存下前面 $x+1$ 的答案（这部分需要记忆化以免超时）；还有一种是走了下去，那么就是考虑 $y \bmod a_x$ 的值，将其作为新的 $y'$ 继续往下探。当然，接下来就不是去 $x-1$ 了，而是在 $a$ 中找到接下来第一个对 $y'$ 可能有影响的位置继续走，那些不可能被影响到的位置就直接跳过好了（反正不影响答案）。

唉怎么这么一长串，跟绕口令似的，代码倒是很简单。哦以及最后记得要 $-1$ 除掉 $0$ 的情况哦 qwq。

::::success[code && [submission](https://atcoder.jp/contests/abc466/submissions/77440083)]
```cpp
#include<bits/stdc++.h>
#define LL long long
#define UInt unsigned int
#define ULL unsigned long long
#define LD long double
#define pii pair<int,int>
#define pLL pair<LL,LL>
#define pDD pair<LD,LD>
#define fr first
#define se second
#define pb push_back
#define isr insert
#define _i128 __int128
using namespace std;
const int N = 2e5+5;
LL T,n,m,p[N],a[N],f[N];
bool vis[N];
LL read(){
    LL su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}
LL sol(LL x,LL yu){
    if(x<=0)return 1;
    LL tmp=yu%a[x-1],res=0;
    if(!vis[x])f[x]=sol(x-1,a[x-1]),vis[x]=1;
    res=yu/a[x-1]*f[x];
    if(tmp){
        int id=lower_bound(a,a+x,tmp)-a;
        res+=sol(id,tmp);
    }
    //cout<<x<<","<<yu<<","<<tmp<<":"<<res<<"\n";
    return res;
}
int main(){
    T=read();
    while(T--){
        n=read(),m=read()+1;
        p[0]=m;
        for(int i=1;i<=n;i++){
            p[i]=read();
            if(p[i]>=p[i-1])i--,n--;
        }
        for(int i=n;i>=0;i--)
            a[i]=p[n-i],vis[i]=0;
        cout<<sol(n,m)-1<<"\n";
    }
    return 0;
}
```
::::

如果本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

以及，昨天是天依宝宝的生日，祝她十四周年快乐喵！！

---

### 题解 9：AT_abc466_f 题解

- 作者：RainRecall（UID 761125）
- 发布时间：2026-07-12 13:03
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/4lyfwy3q

考虑可以将值域按照 $A_1$ 分块分成前面的若干个整块和后面的一个剩余部分，然后前面的每一个整块内的答案显然是相同的，所以其实只要处理两个部分，每个部分再递归到 $A_2$ 进行相同的处理，以此类推。

这个东西看上去复杂度极大，不过我们为这个算法添加记忆化，再分析一下：

- 首先刚开始处理 $A_1$ 时有一个状态。

- 到达 $A_2$ 的时候有两个状态。

- 到达 $A_3$ 的时候有四个状态？其实不对，因为你发现处理 $A_2$ 时的两个状态都会有一边递归到整块，递归出的这两个状态是相同的，所以只有三个状态。

- 到达 $A_4$ 的时候同理，三个状态分出的六个状态中，有三个相同，所以只有四个状态。

这样我们看出来了，好像第 $i$ 层只有 $i$ 个状态，所以是 $O(n^2)$，但是这也过不了啊？

进行一步小剪枝，我们发现 $A_i\ge A_{i-1}$ 的 $A_i$ 肯定是不起作用的，因此可以将整个序列化成一个递减的序列。

常数好像优化了一点，但是还是 TLE，复杂度好像没变哎。

我们 dfs 的时候处理一个值域的时候，也可以发现对于 $A_i$ 超过这个值域的 $A_i$ 是没有用的，所以可以向后二分第一个在值域内的 $A_i$，然后进行下一步 dfs。

哎我怎么过了？是数据水了吗？

我们分析一下到底有多少状态，首先整块递归到下一个的状态只有 $O(n)$ 个，称这样的为主状态。主状态除了递归到下一个主状态处理外，还会产生非主状态，非主状态也会递归到一个主状态和非主状态。但是非主状态在递归时，由于我们进行了那一步二分操作，递归到的新非主状态是原状态的值域对一个在值域内的数取模，**其至少减半**，于是每个主状态产生的非主状态链只有 $O(\log V)$ 的长度，总状态数 $O(n\log V)$。

因此，直接采用开始的记忆化搜索，加上二分的优化，即可做到 $O(n\log n\log V)$ 的时间复杂度，可以通过本题。

---

### 题解 10：题解：AT_abc466_f [ABC466F] Many Mod Calculation

- 作者：_Weslie_（UID 511959）
- 发布时间：2026-07-13 22:40
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/10jaq1nb

何意味题。

如果你看不懂官解，可以看我这篇。

## 核心思路

首先，如果你想把原条件转化为 $\sum k_iA_i \le X$ 的求解个数话，那你就像我一样，perf 完了，因为这是个 NP-Hard。

我们考虑暴力，但是如果要枚举 $[1,X]$ 中的所有数，那就直接 T 飞。

先完成从 $[1,X]$ 到 $[0,X+1)$ 的转化。这个是为什么，稍后再说。

我们先考虑对 $[0,X]$ 中的数对 $A_1$ 取模。记 $val=(X+1)\bmod A_1$，$t=\dfrac{X}{A_1}$。那么取模完后，$[0,A_1-1]$ 内的数都会有至少 $t$ 个，其中 $[0,val-1]$ 中的数会有 $t+1$ 个，其余数 $t$ 个。那么我们把它们拆成 $t$ 个 $[0,A_i)$ 和一个 $[0,val)$。这就是为什么转化为 $[0,X+1)$，目的就是和后面统一，避免分类讨论。

这个思路我们依然可以对 $A_2$ 使用。只要 $[0,w)$ 中，$w>A_2$，那么就可以把 $[0,w)$ 对 $A_2$ 取模之后的东西拆开。

那么我们可以使用一个优先队列维护上一次取完模之后剩下的区间，对 $A_i$ 操作时，直接按照上面的方法模拟即可。

::::success[Code]

```
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define int long long
#define fi first
#define se second
const int N=300005;
int n;
ll x,a[N];
priority_queue<pair<ll,ll> >q;
void solve(){
	cin>>n>>x;
	for(int i=1;i<=n;i++){
		cin>>a[i];
	}
	while(!q.empty())q.pop();
	q.push(make_pair(x+1,1));
	for(int i=1;i<=n;i++){
		while(!q.empty()&&q.top().fi>a[i]){
			pair<ll,ll>u = q.top();
			q.pop();
			int cnt=u.se;
			while(!q.empty()&&q.top().fi==u.fi){
				cnt+=q.top().se;
				q.pop();
			}
			q.push(make_pair(a[i],u.fi/a[i]*cnt));
      //[0,a[i].u) 有 u.fi/a[i]*cnt 个
			if(u.fi%a[i]!=0){
				q.push(make_pair(u.fi%a[i],cnt));
			}
		}
	}
	ll ans=0;
	while(!q.empty()){
		ans+=q.top().se;
		q.pop();
	}
	cout<<ans-1<<'\n';
} 
signed main(){
	ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
	int T;cin>>T;
	while(T--)solve();
	return 0;
}

```
::::

## 复杂度分析

优先队列自带一个 $\log$。问题就在于你要看优先队列里有多少状态。

$m$ 作为模数时，一个 $[0,x)$ 可以变成 $[0,m)$ 和 $[0,x\bmod m)$。

其中 $x\bmod m\le \dfrac{x}{2}$（显而易见，证明考虑对 $m<\dfrac{x}{2}$ 与 $m\ge \dfrac{x}{2}$ 讨论），所以产生的总状态数中 $[0,x\bmod m)$ 至多 $O(\log X)$，加上 $[0,m)$，是 $O(n\log X)$ 的。

加上优先队列 $\log n$，总复杂度 $O(n\log n\log X)$。

---

### 题解 11：题解：AT_abc466_f [ABC466F] Many Mod Calculation

- 作者：ToastBread（UID 545809）
- 发布时间：2026-07-11 22:11
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/fpoa7uan

好题。昨天才写的 trick。

推荐尝试：[CF438D](https://www.luogu.com.cn/problem/CF438D)。

## 题解

**下文的分析是 $0\sim x$ 的情况，最终答案为下文得出的答案 $-1$**。

定义一个区间为一段满足 $f(x)$ 单调递增的 $x$ 组成的区间。

考虑每一个 $a_i$，这会把原来的一段长度为 $l$ 的区间拆分成$\lfloor \frac{l}{a_i} \rfloor$ 个长度为 $a_i$ 的区间和至多一个长度为 $l\bmod a_i$ 的剩余区间。

每一个区间都恰好有一个 $f(x)=0$ 的数。答案即为区间的数量。

::::info[如何理解]

考虑只有一个数 $a_1$，此时 $f(x)=x\bmod a_1$。

画出 $(x,f(x))$ 的图形，如下图所示。

:::align{center}
![](https://cdn.luogu.com.cn/upload/image_hosting/zfgiyx8k.png)
图 1，$0\leq x\leq 17$ 时 $y=x\bmod 7$ 的图像。
:::

不难发现，原本长度为 $x$ 的区间被我们分割成了 $\lfloor \frac{x}{a_1} \rfloor$ 个长度为 $a_1$ 的完整区间和至多一个长度为 $x\bmod a_1$ 的剩余区间。

---

考虑加上第二个数 $a_2$，此时 $f(x)=(x\bmod a_1)\bmod a_2$。图像如下图所示。

:::align{center}
![](https://cdn.luogu.com.cn/upload/image_hosting/cn0smfsl.png)
图 2，$0\leq x\leq 17$ 时 $y=(x\bmod 7)\bmod 3$ 的图像。
:::

此时：
- 原本每个长度为 $a_1$ 的完整区间被分割成了 $\lfloor \frac{a_1}{a_2} \rfloor$ 个长度为 $a_2$ 的完整区间和至多一个长度为 $a_1\bmod a_2$ 的剩余区间
- 原本长度为 $x\bmod a_1$ 的剩余区间被分割成了 $\lfloor \frac{x\bmod a_1}{a_2}\rfloor$ 个长度为 $a_2$ 的完整区间和至多一个长度为 $(x\bmod a_1)\bmod a_2$ 的剩余区间。

::::

---

如果我们暴力完成分裂区间的操作的话，时间复杂度将会是 $O(n2^n)$ 的。考虑优化。

一个比较好的优化是让所有长度相同的区间合并它们的信息，记录它们出现的次数。此时恰好有一组完整区间和若干剩余区间。每次拆分暴力拆分每一个区间长度。复杂度降低为 $O(n^2)$，但还不够好。

我们断言：每个剩余区间的长度发生变化的次数至多为 $O(\log x)$ 次。

:::info[证明]
考虑长度发生变化的情景。

一个长度 $l$ 只会在 $l>a_i$ 时发生变化，此时 $l$ 变化后的值$l'=l\bmod a_i$最多是 $a_i-1$，在 $l=ka_i-1,k>1$ 时取得。

因此，最坏情况下，$l'=\frac{l+1}{2}$。显然这个操作会在 $O(\log x)$ 次操作后结束。
:::

因此就好办了，每次我们暴力拆分所有长度 $>a_i$ 的区间，并把得到的新区间记录下来。这样时间复杂度为 $O(n\log x\log n)$。这里的 $\log n$ 是因为二分或者 `map`。

没理解的看代码。

## 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
#define homo_number 114514
#define int long long
int tc,n,a[500005],rn,x,p,ans;
map<int,int> mp,emp;
map<int,int>::iterator it;
signed main()
{
	cin>>tc;
	while(tc--)
	{
		n=0;
		a[0]=2000000000000000000;
		cin>>rn>>x;
		for(int i = 1; i <= rn; i++)
		{
			cin>>p;
			if(p>=a[n]) continue;//小优化，如果这个 a 改变不了任何区间就舍弃
			n++;
			a[n]=p;
		}
		mp.clear();
		mp[x+1]=1;
		for(int i = 1; i <= n; i++)
		{
		/*
		注意这里对每个区间操作是不对的，只应该对长度 >a_i 的区间操作。
		下面写很多的 it 就是为了实现这个。
		*/
			it=mp.end();
			it--;
			for(;; it--)
			{
				if(it->first<=a[i]) break;//区间操作结束
				if((it->first)>=a[i]) mp[a[i]]+=(it->second)*((it->first)/a[i]);//拆分的完整区间
				if((it->first)%a[i]) mp[(it->first)%a[i]]+=(it->second);//拆分的剩余区间
				if(it==mp.begin()) break;
			}
			it++;
			if(it!=mp.end()) mp.erase(it,mp.end());//删所有操作过的原区间
		}
		ans=0;
		for(it = mp.begin(); it != mp.end(); it++)
		{
			ans+=it->second;//每个区间都恰好有一个 x 使得 f(x)=0
		}
		cout<<ans-1<<'\n';//需要注意上面的计算考虑了 x=0 的情况，这里要减掉 0
	}
	return 0;
}
```

---

### 题解 12：AT_abc466_f

- 作者：jojo222（UID 1046434）
- 发布时间：2026-07-13 21:34
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/0ofgwsbg

### 赛时方法
注意到从 $1$ 开头计数的很不友好，因为模一个数结果可能是 $0$，因此先把 $0$ 补上，输出时个数再减 $1$。

维护每套一层后取到的值（不去重），考虑把值分成几段，每段的信息是 $[0,v-1]$ 和 $cnt$，最后数出 $v>0$ 的段数。  
后面为了方便，一个段用 $(v,cnt)$ 表示。

为什么要这么分段？
- 模一个数后的取值总会是几个完整的段和一个从 $0$ 开头的段。
- $a_i$ 是 $10^{18}$ 量级，不可能一个一个插入，只好维护个数。

考虑套上一层后的取值变化：
1. 首先枚举每一个段，它们是互相独立、可以叠加的。
2. 对于每一个段，会产生 $(a_i,\large\lfloor\frac v{a_i}\rfloor\normalsize\times cnt)$ 和 $(v\bmod a_i,cnt)$。

一些优化：
- 当 $min(a_1,a_2,\cdots,a_{i-1})\le a_i$ 时，模它是无意义的，可以跳过。
- $(a_i,\large\lfloor\frac v{a_i}\rfloor\normalsize)$ 可以被优化为 $(a_i,\sum\large\lfloor\frac v{a_i}\rfloor\normalsize)$，最简单的去重，减小段数。

时间复杂度 $O(n^2)$。

```cpp
int t, n, x, c, mn, ans;
pii a[200005];
signed main()
{
	read(t);
	while(t--)
	{
		read(n, x);
		c = ans = 0, mn = 1e18;
		a[++c] = {x+1, 1};
		rep(i, 1, n)
		{
			read(x);
			if(x >= mn) continue;
			mn = min(mn, x);
			int y = 0;
			rep(j, 1, c) y += a[j].g1 / x * a[j].g2, a[j].g1 %= x;
			a[++c] = {x, y};
		}
		rep(i, 1, c)
			if(a[i].g1) ans += a[i].g2;
		write(ans-1, '\n');
	}
	return 0;
}
```
### 正解
引理：当 $x\ge y$ 时，$x\bmod y<\large\frac x2$。
:::success[证明]
1. $y\le\large\frac x2$，$x\bmod y<y\le\large\frac x2$。
2. $y>\frac x2$，$x\bmod y=x-y<\large\frac x2$。
:::
结合题目，可以发现 $(v,cnt)$ 变成 $(v\bmod a_i,1)$ 是不会超过 $\log v$ 次的。结合前面的第 $2$ 个优化，在去重的情况下，最多有 $n+1$ 个段。因此变化次数是 $O(n\log v)$ 的。

那前面为什么时间复杂度那么高？  
其实我们进行了一些不必要的变化：当 $v<a_i$ 的时候，整个段是不变的。

跳过方法：用优先队列维护段，只做 $v\ge a_i$ 的变化。

时间复杂度 $O(n\log n\log v)$。

代码还没写。

---

### 题解 13：题解：AT_abc466_f [ABC466F] Many Mod Calculation

- 作者：jung_le666（UID 1159387）
- 发布时间：2026-07-13 16:56
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/04o336of

## 前言

我怎么感觉这题有原呢。忘了，反正不会做。

## 思路

一个一个数做发现几乎不可能，毕竟模没有什么结合律，于是考虑整体做。  
事先把范围从 $[1,x]$ 改为 $[0,x+1)$，然后发现 $0$ 一定符合要求，之后减掉即可。

考虑 $[0,S)$ 整体模 $M(M\le S)$ 会变成什么。  
注意到 $[kM,kM+M)(k\in Z)$ 整体模 $M$ 会变成 $[0,M)$。而 $[0,S)$ 可以视为 $\lfloor\frac{S}{M}\rfloor$ 个 $[kM,kM+M)(k\in Z)$ 和一个 $[S-S\bmod M,S)$，然后取模就变成了 $\lfloor\frac{S}{M}\rfloor$ 个 $[0,M)(k\in Z)$ 和一个 $[0,S\bmod M)$，发现变成了和最开始相近的样子。  
这么做看着比较对，于是我们考虑把区间用单调队列存储，以右端点为关键字从大到小维护。一直分裂直到最大的右端点已经小于模数，也就是无法继续分裂。  
发现这样特别慢。考虑优化。注意到我们只关心右端点，于是考虑把右端点相同的区间合并起来。

众人以为这只是一个普通的常数优化，但官解告诉了我们，这样复杂度就是对的了。  
考虑把分裂出来的区间分开看。  
一种是普通的 $[0,A_i)$，此时最多有 $N$ 个。  
另一种是 $[0,S\bmod A_i)$，此时注意到 $S\bmod A_i$ 要么等于 $S$，要么小于 $S$ 的一半。于是以 $S$ 为开头的区间最多分裂出 $O(\log S)$ 个不为 $[0,A_i)$ 的区间。  
由于你有 $O(n)$ 个初始区间（给你的 $[0,X+1)$ 和分裂出来的 $[0,A_i)$），所以区间数是 $O(n\log V)$ 的，由于使用优先队列，多一个 $\log$，不管怎么样能过了。

不要忘了把最开始的 $0$ 减掉。

## code

```cpp line-numbers
#include<bits/stdc++.h>
#define ll long long
#define MAXN 200005
#define vec vector<ll>
#define pii pair<ll,ll>
using namespace std;
ll min(ll a,ll b){return (a<b?a:b);}
ll max(ll a,ll b){return (a>b?a:b);}

struct qj{
    ll rp,cnt;
};
struct cmp{
    bool operator()(qj a,qj b){
        return a.rp<b.rp;
    }
};
priority_queue<qj,vector<qj>,cmp> q;
ll t,n,x,a[200005],ans;
void solve(){
    cin>>n>>x;
    for(int i=1;i<=n;i++){
        cin>>a[i];
    }
    while(!q.empty())q.pop();
    q.push({x+1,1});
    qj head;
    for(int i=1;i<=n;i++){
        while(!q.empty() && q.top().rp>a[i]){
            head=q.top();q.pop();
            while(!q.empty() && q.top().rp==head.rp){
                head.cnt+=q.top().cnt;
                q.pop();
            }
            q.push({a[i],head.cnt*(head.rp/a[i])});
            if(head.rp%a[i]!=0)q.push({head.rp%a[i],head.cnt});
        }
    }
    ans=-1;
    while(!q.empty())ans+=q.top().cnt,q.pop();
    cout<<ans<<'\n';
}
int main(){
	ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
	for(cin>>t;t;t--){
        solve();
    }
    return 0;
}
```

---

### 题解 14：雷霆记忆化

- 作者：__biu_biu_biu__（UID 1238483）
- 发布时间：2026-07-11 21:29
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/nm8kw6l7

## 题意
> 给你一个长度为 $n$ 的数组 $A$，定义一个函数 $f(x)$ 表示 $(...((x\bmod A_1)\bmod A_2)...)\bmod A_n$，求在值域范围 $[0,V]$ 内且 $f(i)=0$ 的 $i$ 的个数。

## 题解
考虑从 $0$ 开始，这样会方便一点，之后再减掉即可。

首先，对于两个模数 $A_x,A_y$，如果 $A_x < A_{x+1}$ 且 $x<y$，则 $i\bmod A_x$ 就有 $i<A_x<A_y$，再模 $A_y$ 就没用了，所以可以先将 $A$ 搞成降序的 $B_1,B_2,...,B_m$。

```cpp
mi = LLONG_MAX, m = 0;
for (int i = 1; i <= n; ++i) {
	if (a[i] < mi) {
		b[++m] = a[i], mi = a[i];
	}
}
```

注意这里的 `mi` 一定要赋值 `LLONG_MAX`，不能赋值为 `1e18+4`，因为 `double` 的范围只有 $10^{16}$，赋成 `1e18` 会出现精度问题，场上 WA 一个点的就是这样错的。

在处理完之后，我们考虑记忆化搜索，$g(i,x)$ 表示现在已经要开始对 $B_i$ 取模，且现在的值域范围为 $x$ 时使得 $f(i)=0$ 的 $i$ 的个数。

首先，我们判断这个状态是否枚举过了，可以直接采用之前的答案。
```cpp
auto it = mp.find({i, x});
if (it != mp.end()) return it->second;
```

如果 $x=0$ 或 $i>m$，说明你无法再进行取模了，答案只能为 $i=0$ 的情况，情况数为 $1$。

```cpp
	if (x == 0 || i > m) return 1; 
```

对于一般情况，对于 $x<B_k$，则 $i\in [1,k]$ 中 $B_i$ 的取模是无用的，所以可以二分出第一个有用的 $B_{p}$。

```cpp
int p = lower_bound(b + i, b + m + 1, x, greater<int>()) - b;
```

如果二分没有这个 $p$，则仍然只有 $0$ 可以。
```cpp
if (p == m + 1) return mp[{i, x}] = 1;
```

则对于 $x$ 和 $B_p$，肯定有 $\frac{x}{B_p}$ 个 $0\sim {B_{p}}-1$ 的循环，相当于 $\frac{x}{B_p}\times g(p+1,B_p-1)$。

对于剩下的部分 $\lfloor\frac{x}{B_p}\rfloor \times B_p+1\sim x$，就相当于值域在 $[0,x\bmod B_p]$，这一部分的答案为 $g(p+1,x\bmod B_p)$。

```cpp
return mp[{i, x}] = x / b[p] * dfs(p + 1, b[p] - 1) + dfs(p + 1, x % b[p]);
```

开始即为 $g(1,V)$，表示开始对第一个数取模，且值域为 $[0,V]$ 时的答案。
## 时间复杂度证明
首先你的 $g(p+1,B_p-1)$ 这一块的复杂度是可以卡满的，然后你每次取模 $x$ 至少会减半，所以 $g(p+1,x\bmod B_p)$ 是 $O(\log V)$ 的复杂度，两者加起来，总复杂度上限不超过 $n\log V$。

:::info[完整代码]
[AC 记录](https://atcoder.jp/contests/abc466/submissions/77389149)，跑得比较快。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int unsigned long long
int t, n, a[1000005], x, b[1000005], m, mi;
map<pair<int, int>, int> mp;
int dfs(int i, int x) {
	if (x == 0 || i > m) return 1; 
	auto it = mp.find({i, x});
	if (it != mp.end()) return it->second;
	int p = lower_bound(b + i, b + m + 1, x, greater<int>()) - b;
	if (p == m + 1) return mp[{i, x}] = 1;
	return mp[{i, x}] = x / b[p] * dfs(p + 1, b[p] - 1) + dfs(p + 1, x % b[p]);
}
signed main() {
	cin >> t;
	while (t--) {
		cin >> n >> x, mi = LLONG_MAX, m = 0;
		for (int i = 1; i <= n; ++i) cin >> a[i];
		for (int i = 1; i <= n; ++i) if (a[i] < mi) b[++m] = a[i], mi = a[i];
		mp.clear();
		cout << dfs(1, x) - 1 << '\n';
	}
}
```
:::

---

### 题解 15：题解：AT_abc466_f [ABC466F] Many Mod Calculation

- 作者：lzm2025（UID 1819921）
- 发布时间：2026-07-13 11:14
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/92xnbuqw

## 题意简述
给定 $\{a_n\}$，记：
$$f(x) = (((x \bmod a_1) \bmod a_2) \bmod \dots) \bmod a_n$$

求 $\sum_{i=1}^X [f(i) = 0]$。

## 思路
令 $cnt_i$ 表示 $[0,a_i)$ 中满足 $(((x \bmod a_{i+1}) \bmod a_{i+2}) \bmod \dots) \bmod a_n = 0$ 的 $x$ 的数量。令 $g(x,i)$ 表示 $[0,x]$ 中满足 $(((y \bmod a_{i+1}) \bmod a_{i+2}) \bmod \dots) \bmod a_n = 0$ 的 $y$ 的数量。

由于 $x \bmod a_{i+1}$ 存在以 $a_{i+1}$ 为周期的循环，不难得到递推式：

$$cnt_i = \lfloor \frac{a_i - 1}{a_{i+1}} \rfloor cnt_{i+1} + g((a_i - 1) \bmod a_{i+1},i+2)$$

考虑如何求出 $g(x,i)$。处理 $a_i$ 时，$x \bmod a_i$ 会出现长为 $a_i$ 的循环，共有 $\lfloor \frac{x}{a_i} \rfloor$ 个，每个循环内有 $cnt_i$ 个合法。故有：

$$g(x,i) = \lfloor \frac{x}{a_i} \rfloor cnt_i + g(x \bmod a_i, i+ 1)$$

注意到 $a_i > x$ 时上式并没有意义，而在 $a_i \le x$ 时经过一次迭代 $x$ 至少减小一半。故可以找到 $a_i$ 后第一个小于 $x$ 的 $a_j$，对 $a_j$ 进行操作。终止条件是 $x = 0$ 或者找不到合法的 $j$，此时只有 $0$ 满足，返回 $1$ 即可。

这时我们面临着一个问题：$\{a_n\}$ 不单调，无法使用二分。对于 $a_i < a_{i+1}$ 的 $i$，$(x \bmod a_i) \bmod a_{i+1} = x \bmod a_i$，$a_{i+1}$ 无作用，故可以删去。删去后，$\{a_{n'}\}$ 单调递减，问题得到解决，计算 $g$ 的时间复杂度降到了 $O(\log x \log n)$。

最后我们再计算答案。为方便讨论，将原式化为 $\sum_{i=0}^X [f(i)=0]-1$。$0 \sim X$ 对 $a_1$ 取模的值有 $\lfloor \frac{X}{a_1} \rfloor$ 个循环，每个循环的答案均为 $cnt_1$。剩余 $x \bmod a_1$ 个数直接调用 $g(x \bmod a_1,1)$ 即可。

总时间复杂度 $O(n \log n \log V)$，其中 $V$ 为 $X$ 和 $a_i$ 的值域。空间复杂度 $O(n)$，足以通过本题。

## 代码
注意 $g$ 函数的 corner case 比较多。
```cpp
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
int t, n;
ll x, na;
ll a[200007];
int cur;
int find(int l, ll val) {
  int r = cur, mid, res = -1;
  while (l <= r) {
    mid = (l + r) >> 1;
    if (a[mid] <= val) {
      res = mid;
      r = mid - 1;
    } else
      l = mid + 1;
  }
  return res;
}
ll cnt[200007];
ll getans(ll mx, int idx) {
  ll res = 0;
  int nxt;
  while (true) {
    if (mx == 0) {
      res++;
      break;
    }
    nxt = find(idx, mx);
    if (nxt == -1) {
      res++;
      break;
    }
    res += mx / a[nxt] * cnt[nxt];
    mx = mx % a[nxt];
    idx = nxt + 1;
  }
  return res;
}
signed main() {
  cin.tie(nullptr);
  cout.tie(nullptr);
  ios::sync_with_stdio(false);
  cin >> t;
  while (t--) {
    cin >> n >> x;
    cur = 0;
    for (int i = 1; i <= n; i++) {
      cin >> na;
      if (cur == 0 || na < a[cur])
        a[++cur] = na;
    }
    cnt[cur] = 1;
    for (int i = cur - 1; i >= 1; i--)
      cnt[i] = (a[i] - 1) / a[i + 1] * cnt[i + 1] +
               getans((a[i] - 1) % a[i + 1], i + 2);
    cout << x / a[1] * cnt[1] + getans(x % a[1], 1) - 1 << '\n';
  }
}
```

---

### 题解 16：AT_abc466_f sol

- 作者：Su777（UID 785752）
- 发布时间：2026-07-11 23:40
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ofag7g20

### 题意

给定一个形如 $(\dots((x\operatorname{mod} A_1)\operatorname{mod} A_2)\dots)\operatorname{mod} A_n=0$ 的方程，求 $[1,X]$ 范围内有多少个方程的整数解。

### 思路

**与官方题解不同，这里所有区间均为左闭右闭区间**。

从 $n$ 到 $1$ 倒推会遇到很多分类讨论，很麻烦。因此就考虑从最初始的 $x$ 正着推，但是要进行一些优化。

最初是 $X$ 个数，不妨先把 $0$ 加进去，最后再减掉。这样就是一个 $[0,X]$ 的区间。

现在要执行 $x\operatorname{mod} A_1$ 操作了。$[0,X]$ 中的所有数取模后，会变成 $0,1,\dots,A_1-1,0,1,\dots,A_1-1,0,\dots,A_1-1,0,1,\dots,X\operatorname{mod} A_1$。共 $\lfloor \cfrac{X+1}{A_1} \rfloor$ 个 $[0,A_1-1]$ 区间，还有一个 $[0,X\operatorname{mod} A_1]$ 区间。由于很多区间的右端点是一样的，我们可以合并这些区间。在表示区间的时候，便可以使用 `pair<int, int>` 来表示，$(i,j)$ 表示 $j$ 个 $[0,i]$ 区间。

以此类推，把所有的 $A_i$ 都处理一遍，最终每一个区间中都只有一个 $0$，那么答案即为区间数量减一（减掉加进去的 $0$）。

### 优化及复杂度证明

每次只需要处理右端点 $X$ 大于等于 $A_i$ 的区间。因为小于 $A_i$ 的数模 $A_i$ 得到的结果还是本身，对这些区间进行处理是无用的。  
考虑一个最坏情况：$n=2\times 10^5,X=10^{18}$，前 $\frac{n}{2}$ 个 $A_i$ 较小，后 $\frac{n}{2}$ 个 $A_i$ 均为 $10^{18}$，在前面的操作把 $[0,X]$ 切碎成很多区间后，后面的操作都把所有区间无效处理了 $\frac{n}{2}$ 遍，复杂度是 $O(n^2\log n)$ 的。  
为了实现该优化，每次都要尽量处理大的区间，处理完后得到的两个小区间 $[0,A_i-1]$ 和 $[0,X\operatorname{mod}A_i]$ 的右端点都小于 $A_i$，在本轮中不用再被处理。  
每次都取到最大值，那么考虑把所有区间右端点的值放在一个大根堆里，每次取出堆顶进行处理。

到这里还有一个优化：所有右端点相同的元素，合并起来一起计算。这样我们把大根堆中的数据类型改为 `pair`，第一个值表示区间右端点，第二个值表示有多少个这样的区间，每次取出堆顶所有右端点相同的区间合并后处理。  
若不进行合并操作，若 $X=10^{18}$ 且 $A_1=2$ 就直接区间数量爆炸了。

优化过后的复杂度证明：如果一个区间 $[0,X]$ 满足 $X\geq A_i$，根据数论性质有 $X \operatorname{mod} A_i \leq \frac{x}{2}$（如果超过一半都是余数，为什么不把余数中的一部分拿出来给商），那么每一个**右端点大于等于 $A_i$** 的区间被处理后长度至少减半。因此，一个区间最多被处理 $O(\log X)$ 次就会变成 $[0,0]$，不会再被处理。  
所有 $n$ 次操作中，最多额外引入 $O(n)$ 个标准块区间。那么大根堆每次维护的代价为 $O(\log n)$，乘起来的总复杂度是 $O(n\log n\log x)$，可以通过。

```cpp
#include <bits/stdc++.h>
using namespace std;

typedef long long ll;
typedef pair<ll, ll> PII;
const ll N = 2e5 + 10;
ll n, x, a;
inline void solve() {
    cin >> n >> x;
    priority_queue<PII> heap;
    heap.push({x, 1});
    for (int i = 1; i <= n; i ++) {
        cin >> a;
        while (!heap.empty()) {
            ll now = heap.top().first, cnt = heap.top().second;
            if (now < a) break; // 第一个优化，若最大的右端点已经小于 a[i]，说明所有右端点大于等于 a[i] 的区间都被处理，直接结束这一轮
            heap.pop();
            // 第二个优化，取出堆顶所有右端点相同的区间
            while (!heap.empty() && heap.top().first == now) {
                cnt += heap.top().second;
                heap.pop();
            }
            if (now / a * cnt > 0)
                heap.push({a - 1, now / a * cnt});
            heap.push({now % a, cnt});
        }
    }
    ll sum = 0;
    while (!heap.empty()) {
        sum += heap.top().second;
        heap.pop();
    }
    cout << sum - 1 << "\n";
}

int main() {
    ios::sync_with_stdio(0); cin.tie(0);
    int T; cin >> T;
    while (T--) solve();
    return 0;
}
```

---

### 题解 17：题解：AT_abc466_f [ABC466F] Many Mod Calculation

- 作者：lw393（UID 1033990）
- 发布时间：2026-07-13 09:09
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/p0tsoi9y

一个较为关键的结论：一旦取模能让数变小，就一定会让这个数至少减半。

证明：当 $(x\bmod y) < x$，说明 $x = py+q$，那么 $x\bmod y = q$，由于 $q < y$，所以 $q < py$，所以 $x\bmod y < \frac x 2$。

另一个性质：$A_i < A_j$ 且 $i < j$，$j$ 一定不用考虑。

这是因为 $j$ 一定不会对数产生任何影响。

这样我们假设得到原序列去掉不用考虑的数以后的序列为 $B_{1\sim n}$。

我们知道任何一个数可以直接 $O(\log V)$ 次跳跃后变成 $0$ 或者走到了最后一个位置。

这样我们思考如何让它更快！

我们定义 $D_i$ 表示 $0\sim B_i - 1$ 在序列为 $B_{i\sim n}$ 中会有多少最后变成 $0$。此时我们可以直接跳！找到第一个比 $B_i - 1$ 小的位置，然后计算会有多少个整周期，累加贡献，然后将 $B_i - 1$ 取模上那个数，这些我们需要进一步统计，往后继续跳……

跳的时候直接二分即可。

最后我们对 $X$ 同样跑一边操作即可。

做到 $O(N\log N\log V)$。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long

void solve() {
	int n, x; cin >> n >> x;
	vector<int> a; int minn = 1000000000000000001;
	for(int i = 1; i <= n; i++) {
		int x; cin >> x;
		if(x < minn) a.push_back(x), minn = x;
	} n = a.size();
	vector<int> d(n + 1);
	for(int i = n - 1; i >= 0; i--) {
		int res = 0; int now = i + 1, V = a[i] - 1;
		while(now < n) {
			auto it = lower_bound(a.begin() + now, a.end(), V, greater<int>());
			if(it == a.end()) break;
			int k = it - a.begin();
			res += (V / a[k]) * d[k];
			V %= a[k]; now = k + 1;
		} res++; d[i] = res;
	}
	int res = 0, now = 0, V = x;
	while(now < n) {
		auto it = lower_bound(a.begin() + now, a.end(), V, greater<int>());
		if(it == a.end()) break;
		int k = it - a.begin();
		res += (V / a[k]) * d[k];
		V %= a[k]; now = k + 1;
	} cout << res << '\n';
}

signed main() {
	ios::sync_with_stdio(false);
	ios_base::sync_with_stdio(false);
	cin.tie(0), cout.tie(0);
	// For Problem with file IO
	// #ifndef CPH
	//   freopen(".in", "r", stdin);
	//   freopen(".out", "w", stdout);
	// #endif
	int t = 1;
	cin >> t;
	while(t--) {
		solve();
	}
	return 0;
}
```

---

### 题解 18：题解：AT_abc466_f [ABC466F] Many Mod Calculation

- 作者：LonelyLunar（UID 1652521）
- 发布时间：2026-07-13 09:33
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/dybjmm7w

首先对于原数组取前缀 $\text{min}$ 是显然的。令取前缀 $\text{min}$ 并去重之后的数组为 $B$，大小为 $m$。

我们设 $G(i,V)$ 表示：在 $[0, \ V]$ 内，满足$x \bmod B_i \ \bmod B_{i+1} \ ... \ \bmod B_m = 0$ 的个数。
  
令 $x = k \times B_i +(x \ \bmod B_i)$。

我们发现，$k$ 的取值范围可以表示为 $[0,\lfloor \frac{V}{B_i} \rfloor]$。当 $k < k_{max}$ 时，余数 $r$ 可以在 $[0,B_i-1]$中取值。当 $k = k_{max}$ 时，余数 $r$ 只能在 $[0,V \ \bmod B_i]$ 中取值。

综上可以得到递推式：
$$
G(i,V) = \lfloor \frac{V}{B_i} \rfloor \times G(i+1,B_i-1) + G(i+1, V \ \bmod \ B_i)
$$

我们令 $V_i = V,V_{i+1} = V_i  \ \bmod \ B_i$，我们发现这个东西可以从 $m$ 到 $1$ 倒着递推出来一个：
$$
G(i,V) = \sum_{j=i}^{m} \lfloor \frac{V_j}{B_j} \rfloor \times G(j+1,B_j-1) + G(m+1, V_{m+1})
$$

同时，因为 $B_{m+1}$ 并不存在，所以 $G(m+1, V_{m+1}) = 1$，即答案只有 $0$ 本身。

我们观察到 $B$ 数组时有序的，所以可以二分找到第一个 $V_j > B_j$ 的位置，然后就做完了。
```cpp
#include <bits/stdc++.h>
using namespace std;
const int mod = 1e9+7;
const int mxn = 5e5+5;
#define cty cout<<"Yes"<<endl
#define ctn cout<<"No"<<endl
using ll = long long;
using i128 = __int128;
using pii = pair<int,int>;
using arr3 = array<int,3>;

int n;
ll X;
ll a[mxn];
ll tb[mxn];
ll c[mxn];
ll G(int i,ll V,vector<ll> &b){
    ll res = 0;
    int m = b.size()-1;
    while(V>0&&i<=m){
        auto it = lower_bound(b.begin()+i,b.end(),V,greater<ll>());
        if(it==b.end()) break;
        int pos = it-b.begin();
        res+=(V/b[pos])*c[pos];
        V%=b[pos];
        i = pos+1;
    }
    return res+1;
}
void LonelyLunar_solve(){
    cin>>n>>X;
    for(int i = 1;i <= n; i++){
        cin>>a[i];
        if(i==1) tb[i] = a[i];
        else tb[i] = min(tb[i-1],a[i]);
    } 
    vector<ll> b;
    // int m = unique(b+1,b+n+1)-b-1;
    b.push_back(0);
    for(int i = 1;i <= n; i++){
        if(b.back()!=tb[i]) b.push_back(tb[i]);
    }
    int m = b.size()-1;
    // for(int i = 1;i <= m; i++) cout<<b[i]<<" ";
    c[m+1] = 0;
    for(int i = m;i >= 1; i--){
        c[i] = G(i,b[i]-1,b);
    }
    ll res = G(1,X,b)-1;
    cout<<res<<endl;
}

int main(){
    ios::sync_with_stdio(0);
    cin.tie(0);
    // cout.tie(0);

    int _ = 1;
    cin>>_;
    while(_--) LonelyLunar_solve();
    return 0;
}*
```

---

### 题解 19：题解：AT_abc466_f [ABC466F] Many Mod Calculation

- 作者：chenyongxi3（UID 1047464）
- 发布时间：2026-07-14 12:50
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/wikavd36

[更好的阅读体验？](https://blog.jqcyx.qzz.io/p/%E9%A2%98%E8%A7%A3at_abc466_f/)

气笑了，C 放一个交互然后 D/E/F 放三个简单题。

---

首先注意到 $a$ 只有单调递减的一部分有用。

:::success[证明]

考虑一个 $a_i \geq a_{i-1}$。

当一个数从前面过来，一定会对 $a_{i-1}$ 取模。根据取模的性质，得到的结果一定小于 $a_{i-1}$，也就是小于 $a_i$，这样的取模是没有意义的。

:::

因此我们取 $a$ 单调递减的一部分 $b$，记 $b$ 的长度为 $k$。

考虑一个函数 `f(ll v,int i)` 表示 $x \in [0,v]$ 满足 $x \bmod b_{i+1} \bmod b_{i+2} \bmod b_{i+3} \bmod \ldots \bmod b_k$ 的 $x$ 的个数。一些边界条件是 $v<0$ 和 $i>k$。

显然只有满足 $b_j \leq v$ 的模数是有效的。由于 $b$ 单调递减，使用二分即可在 $O(\log k)$ 的时间内找到满足条件的第一个位置 $j$。

此时我们的 $[0,v]$ 被分成了若干段，由若干段整块和一个可能没有的零块组成。每一个整块的长度都是 $b_j$，因为在模完 $b_j$ 之后这几个整块的区间都会变成 $[0,b_j-1]$，于是答案就是 `f(b[j]-1,j+1)`。然后剩下一个散块答案即为 `f((v+1)%b[j]-1,j+1)`。

现在我们来分析时间复杂度。

由于对于确定的 $b$ 序列，我们计算整块的答案 `f(b[j]-1,j+1)` 是可以预处理的，并且若 $j$ 从大向小进行遍历，那么已经预处理出来的数字也可以使用。

有一个关键的观察：

`(v+1)%b[j]-1` 每次至少减少一半！

:::success[证明]

由于 $b_j < v$，于是可以进行分类讨论。

- $b_j \leq \frac{v}{2}$

  根据取模的性质，新的 $v'$ 一定有 $v' < b_j \leq \frac{v}{2}$。

- $b_j > \frac{v}{2}$

   于是 $\lfloor \frac{v}{b_j} \rfloor = 1$，则 $v' = v \bmod b_j = v - b_j < v - \frac{v}{2} = \frac{v}{2}$。

:::

因此向后搜索的深度是 $O(\log V)$ 的，单次调用复杂度 $O(\log k \log V)$，则预处理复杂度为 $O(k \log k \log V)$，查询 $O(\log k \log V)$。

:::success[code]

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
vector<ll>b;
int n,k;
ll x;
ll dp[200005];
ll dfs(ll v,int i){
	if(v<0)return 0;
	if(i>k)return 1;
	auto it=lower_bound(b.begin()+i,b.end(),v,greater<ll>());
	if(it==b.end())return 1; 
	int j=it-b.begin();
	ll ans=(v+1)/b[j]*dp[j]+dfs((v+1)%b[j]-1,j+1);
	return ans;
}
void solve(){
	scanf("%d%lld",&n,&x);
	b.clear();
    b.push_back(LONG_LONG_MAX);
	for(int i=1;i<=n;i++){
		ll ai;
		scanf("%lld",&ai);
		if(ai<b.back())b.push_back(ai);
	}
	k=b.size()-1;
	dp[k]=1;
	for(int j=k-1;j>=1;j--)dp[j]=dfs(b[j]-1,j+1);
	printf("%lld\n",dfs(x,0)-1);
}
int main(){
	int T;
	scanf("%d",&T);
	while(T--){
		solve();
	}
	return 0;
}

```

:::

---

