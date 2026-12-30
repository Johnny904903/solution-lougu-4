# AT_arc208_b [ARC208B] Sum of Mod

- 难度：提高+/省选−（difficulty=4）
- 标签：二分, 构造
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc208_b

## 题目描述

给定正整数 $N$ 和 $K$。

请你找出一个长度为 $N$ 的正整数序列 $A = (A_1, A_2, \ldots, A_N)$，满足以下所有条件，并且 $A_N$ 的值最小：

- $A$ 是非递减的。即对于 $1 \le i \le N-1$，都有 $A_i \le A_{i+1}$。
- $\displaystyle \sum_{i=1}^{N-1} (A_{i+1} \bmod A_i) = K$。

共有 $T$ 组测试数据，对于每组测试数据，给出一个满足上述所有条件且 $A_N$ 最小的 $A$。

## 输入格式

输入从标准输入读入，格式如下：

> $T$  
> $\text{case}_1$  
> $\text{case}_2$  
> $\vdots$  
> $\text{case}_T$

每组测试数据格式如下：

> $N$  $K$

## 输出格式

按顺序输出每组测试数据的答案，每组一行。

对于每组测试数据，请输出满足条件且 $A_N$ 最小的 $A$，格式如下：

> $A_1$ $A_2$ $\ldots$ $A_N$

如果有多组 $A$ 满足条件且都能取得最小的 $A_N$，则输出其中任意一种均可。

## 样例

### 样例输入 #1

```text
2
5 3
2 3
```

### 样例输出 #1

```text
1 2 3 4 5
4 7
```

## 提示

### 样例解释 1

考虑第一组测试数据。

$A = (1, 2, 3, 4, 5)$ 是非递减的，并且满足 $\displaystyle \sum_{i=1}^{N-1} (A_{i+1} \bmod A_i) = (2\bmod 1) + (3\bmod 2) + (4\bmod 3) + (5\bmod 4)=3=K$，因此满足所有条件。

不存在其他满足所有条件且 $A_N < 5$ 的 $A$，因此输出 $A = (1, 2, 3, 4, 5)$ 是合法答案。

除此之外，输出 $A = (2, 3, 4, 5, 5)$ 或 $A = (2, 3, 3, 5, 5)$ 也是被接受的。

### 数据范围

- $1 \le T \le 10^5$
- $2 \le N \le 2 \times 10^5$
- 所有测试数据的 $N$ 之和不超过 $2 \times 10^5$。
- $1 \le K \le 10^9$
- 所有输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 15 篇，已抓取 15 篇）

### 题解 1：题解：AT_arc208_b [ARC208B] Sum of Mod

- 作者：zyn0309（UID 864310）
- 发布时间：2025-10-22 10:00
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/pixupduu

[题目传送门](https://www.luogu.com.cn/problem/AT_arc208_b)

容易发现对于一个固定的 $a_1$，它能够得到的最大的 $k$ 是可以扫一遍 $O(n)$ 计算的，且 $a_1$ 越大对应的最大的 $k$ 显然也会越大。直接把 $a_1$ 初值设成 $k+1$ 倒着倍增往回减即可。

时间复杂度 $O(n \log k)$。

[submission](https://atcoder.jp/contests/arc208/submissions/70341900)

---

### 题解 2：题解：AT_arc208_b [ARC208B] Sum of Mod

- 作者：fish_love_cat（UID 754021）
- 发布时间：2025-10-18 01:42
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/iefx0g67

蛮好的题，其实并不是很容易想到二分。

---

显然 $a_i\gets 2a_{i-1}-1$ 可以取得最大化的贡献，同时最小化这一位的值。

因为每一步的贡献都是 $a_i-a_{i-1}$，于是有关键观察：$a_n=a_1+K$。

所以我们考虑二分第一个点的大小。

不断重复上面那个最优秀的构造过程，计算出当前数字作为开头的总共可获得贡献。如果超出目标，那么一定有办法得到方案。

然后再根据第一个点的大小构造方案就做完了。

```cpp
#include<bits/stdc++.h>
#define mk make_pair
#define pb push_back
#define mod 998244353
#define int long long
using namespace std;
int n,k;
bool check(int x){
    int sum=0;
    for(int i=2;i<=n;i++){
        sum+=x-1;
        x=x+x-1;
        if(sum>=k)return 1;
    }
    return 0;
}
void out(int x){
    cout<<x<<' ';
    for(int i=2;i<=n;i++){
        if(k){
            if(k<x)cout<<x+k<<' ',x+=k,k=0;
            else cout<<x+x-1<<' ',k-=x-1,x=x+x-1;
        }else cout<<x<<' ';
    }
    cout<<'\n';
}
void solve(){
    cin>>n>>k;
    int l=2,r=k+1;
    while(l<r){
        int mid=(l+r)>>1;
        if(check(mid))r=mid;
        else l=mid+1;
    }
    out(r);
}
signed main(){
    int t=1;
    cin>>t;
    while(t--)solve();
    return 0;
}
//「像威廉那样子的人，有威廉一个就够了。我们已经做好『开门』的觉悟。已经不需要会让自己希望活下去的理由了。」

//「所以我才问……为什么，妳要说那种令人伤心的话呢……？」

//「妳忘了吗，妖精兵原本就是这样的啊。」

// 缇亚忒扬起嘴角，无力地笑。

---

### 题解 3：题解：AT_arc208_b [ARC208B] Sum of Mod

- 作者：xieqx0709（UID 1036190）
- 发布时间：2025-10-16 12:05
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/9tjjudcc

### 题意
给出 $n$ 和 $k$，构造一个序列 $A=(a_1,a_2,\ldots,a_n)$。

满足对于任意的 $ 1\le i\le n-1 $ 有 $ a_i \le a_{i+1}$（即 $A$ 单调递增），且 $ \displaystyle \sum_{i=1}^{n-1} (a_{i+1} \bmod a_i)=k$。

使得 $a_n$ 最小。
### 思路
因为 $a_n$ 越大，$ \displaystyle \sum_{i=1}^{n-1}(a_{i+1} \bmod a_i)$ 的最大值越大，所以具有单调性。

考虑二分 $a_n$ 的值。

想到二分就简单了，贪心构造 $A$ 可以求最大值。逆序构造答案，构造时如果 $a_{i+1} \bmod a_i$的和过大了，就把 $a_i$ 调大，$ 1\le j\le i-1$ 中 $a_j$ 全为 $1$；否则 $a_i$ 取 $a_{i+1} - \lfloor \frac{a_{i+1}}{2}\rfloor +1$。

可能说得不清楚，实现见代码。

### 代码
```cpp
#include<bits/stdc++.h>
#define int long long
#define endl "\n"
using namespace std;
int q,n,k;
stack<int> ans;
bool f(int x)
{
    int s=0,kk=n-1;
    while(x>2&&kk)//x即为a[kk+1]
    {
        //(x-x/2-1)为a[kk+1]%a[kk]的最大值，s统计和
        s+=(x-x/2-1),x=x/2+1,kk--;
        if(s>=k)//a[i+1]%a[i]总值已经大于k了
            return 1;//返回1
    }
    return 0;//否则a[n]=x时不行
}
signed main(){
    ios_base::sync_with_stdio(0);
    cin.tie(0),cout.tie(0);
    cin>>q;
    while(q--)
    {
        cin>>n>>k;
        int l=1,r=1e18;
        while(l+1<r)//二分a[n]
        {
            int mid=l+r>>1;
            if(f(mid))
                r=mid;
            else l=mid;
        }
        int p=l+1,s=0;//p即为a[n]
        ans.push(p),n--;
        while(n--)
        {
            //p-p/2-1为最大值
            if(s==k)//已经不用值了
                p=1;//a[now]取1
            else if(s+p-p/2-1>k)//取最大值会大于k
                p-=(k-s),s=k;取刚刚好的值
            else s+=p-p/2-1,p=p/2+1;//取最大值
            ans.push(p);
        }
        while(!ans.empty())
            cout<<ans.top()<<" ",ans.pop();
        cout<<endl;
    }
    return 0;
}
```

---

### 题解 4：题解：AT_arc208_b [ARC208B] Sum of Mod

- 作者：NoctMote（UID 948249）
- 发布时间：2026-11-26 20:37
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/s6su4d2g

考虑答案是具有单调性的，$a_1$ 越大，能构造出来的和也就越大，所以考虑二分 $a_1$。

然后考虑一个最优的构造策略，令 $a_i = \min(a_1+k,a_{i-1} \times 2 - 1)$，这种构造方案显然是增长最快的，如果不顶到上界，每次都能增长 $a_{i-1}$，最后如果有 $a_n=a_1+k$ 那么这显然就是一个合法的构造。 

最后求出了最小的 $a_1$ 直接按照这种构造输出即可。

:::success[Code]
```CPP
#include<bits/stdc++.h>
#define int long long
using namespace std;
int n,k;
bool check(int x){
    int now=x;
    for(int i=2;i<=n;i++)now=min(x+k,now*2-1);
    return now==x+k;
}
void work(){
    cin>>n>>k;
    int l=0,r=k+1;
    while(l+1<r){
        int mid=(l+r)>>1;
        if(check(mid))r=mid;
        else l=mid;
    }
    int now=r;
    for(int i=1;i<=n;i++,now=min(r+k,now*2-1))cout<<now<<' ';
    cout<<"\n";
    return;
}
signed main(){
    ios::sync_with_stdio(false);
    cin.tie(0);cout.tie(0);
    int T;cin>>T;
    while(T--)work();
    return 0;
}
```
:::

---

### 题解 5：题解：AT_arc208_b [ARC208B] Sum of Mod

- 作者：CommandSR（UID 844860）
- 发布时间：2026-08-29 10:07
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/y7udrd6t

## Solution

发现这个最大值有单调性，若存在 $a_n=x$ 的序列，则必存在 $a_n>x$ 的序列。

另外固定了 $a_{i+1}$ 后，$a_{i}$ 的值是好确定的，因此考虑二分 $a_n$ 然后看能否构造出来。

我们要求 $a_i>1$ 时，$a_{i+1}\bmod a_i=a_{i+1}-a_i$，否则 $a_{i+1}$ 会更大，显然更劣。

那么确定了 $a_{i+1}$ 后，$a_{i}$ 的值最小可以是 $\lfloor\frac{a_{i+1}}{2}\rfloor+1$。我们贪心地从后往前构造，让每一个 $a_i$ 都取到最小值，直到当前相邻取模的和到达 $k$ 为止。前面没填的数全部填 $1$。

如果最后相邻取模的和到达了 $k$，说明这个序列被成功构造出来了。

时间复杂度大概是 $O(n\log k)$。

**[Code By CommandSR (uid 844860)](https://atcoder.jp/contests/arc208/submissions/78753207)**

---

### 题解 6：题解：AT_arc208_b [ARC208B] Sum of Mod

- 作者：xpigeon（UID 1470997）
- 发布时间：2025-11-13 10:30
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/2d5s5xkm

先观察余数的贡献是如何增长的。

对于 $a_{i+1},a_i$ 两个数而言，贡献在 $[0,a_i-1]$ 的范围内取得。

若想要贡献增长最快的情况下让元素大小变化最小，使 $a_{i+1}=2 \times a_i -1$ 即可。同时不难发现，随着 $a$ 的每个元素逐渐递增，下次余数能取得的贡献也越来越大。如果已经足够到达余数和为 $k$ 的限制，我们可以按需所取，差多少给最后一个数补多少，然后再把末尾几个数构造为相同的来避免无效增长。

所以现在问题重点来到了能否满足余数和为 $k$ 的条件，刚才也说到 $a$ 中元素越大，每次能带来的贡献也就越大，于是我们只需要考虑以哪个数作为 $a_1$ 能够满足条件，这个东西具有单调性，可以二分答案。

时间复杂度 $O(n \log k)$。

（如果实现的比较细心，你会发现二分的左边界不能取到 $1$，因为不会带来贡献，右边界最大 $k+1$，此时只需两个数即可满足条件，不过不细心应该也不会对正确性带来什么问题）

```cpp
int n,k;
void print(int x){
    cout<<x<<" ";
    int res=0;
    for(int i=2;i<=n;i++){
        res=res+x-1;
        if(res>=k){
            res-=(x-1);
            cout<<x+(k-res)<<" ";
            i++;
            while(i<=n){
                cout<<x+(k-res)<<" ";
                i++;
            }
        }
        else cout<<2*x-1<<" ";
        x=2*x-1;
    }
}
bool chk(int x){
    int res=0
    for(int i=2;i<=n;i++){
        res=res+x-1;
        x=2*x-1;
        if(res>=k) return 1;
    }
    return 0;
}
void xpigeon(){
    cin>>n>>k;
    int l=2-1,r=k+1+1;
    while(r-l>1){
        int mid=(l+r)>>1;
        if(chk(mid)) r=mid;
        else l=mid;
    }
    print(r);
}
signed main(){
    ios::sync_with_stdio(false);
    cin.tie(NULL);
    cout.tie(NULL);
    int T;
    cin>>T;
    while(T--) xpigeon();
    return 0;
}
```

---

### 题解 7：题解：AT_arc208_b [ARC208B] Sum of Mod

- 作者：xzy_sf（UID 780320）
- 发布时间：2025-10-22 09:44
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/4xurf5ez

为啥都在说这题简单……我觉得这个题比第一题难。

首先你会发现，如果最后要达到一种最优的序列，那么一定有 $2a_i\ge a_i$。比方说我们需要一个 $3$ 的模数，前面一个数是 $5$ ，那么现在这个数肯定会选 $8$ 而非 $13$。

然后你会发现，此时 $A_N-A_1$ 正是我们要的 $k$ 。也就是说，确定了起始位置，就一定能确定整个序列，包括长度。

考虑如何让长度尽可能的短（因为如果构造出来的序列长度小于 $N$，直接在后面不停填 $A_N$ 即可），也就是说如何让余数增加的越快。设起始数为 $y$ ，那么下一步一定会选择 $y+(y-1)=2y-1$，同理下一步也会选择其两倍减 $1$。

所以说，起始数越大，序列长度越短，那么只需要二分起始数即可。时间复杂度 $O(n\log^2 n)$。

```cpp
#include<bits/stdc++.h>
#define INF 0x3f3f3f3f
#define ll long long
#define il inline
#define fi first
#define se second
using namespace std;
const ll N=2e5+10;
ll T,n,k;
bool check(ll st){
	ll tmp=st,cnt=1;
	while(tmp<st+k){
		tmp*=2,tmp-=1;
		cnt++;
	}
	return cnt<=n;
}
void solve(){
	cin>>n>>k;
	ll tmp=2,cnt=1;
	while(tmp<2+k){
		tmp*=2,tmp-=1;
		cnt++;
	}
	if(cnt<=n){
		tmp=2;
		for(ll i=1;i<=n;i++){
			cout<<tmp<<" ";
			tmp*=2;tmp--;
			if(tmp>k+2) tmp=k+2;
		}
		cout<<"\n";
		return;
	}
	ll l=2,r=k+1;
	while(l<r){
		ll mid=(l+r)>>1;
		if(check(mid)) r=mid;
		else l=mid+1;
	}
	tmp=r;
	for(ll i=1;i<=n;i++){
		cout<<tmp<<" ";
		tmp<<=1;tmp--;
		if(tmp>k+r) tmp=k+r; 
	}
	cout<<"\n";
}
int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	cin>>T;
	while(T--) solve();
	return 0;
}


```

---

### 题解 8：题解 [ARC208B] Sum of Mod

- 作者：cjh20090318（UID 577880）
- 发布时间：2025-10-17 08:56
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/uwcod27o

一眼题。

## 分析

当 $A_i$ 固定时，考虑 $A_{i-1}$ 如何取值 $A_i \bmod A_{i-1}$ 最大。

当 $A_{i-1}=x,A_i = x + (x - 1)$，可以证明当 $A_{i-1}$ 比 $x$ 更大或更小余数都不会超过 $x-1$。

根据这样的方式构造，设 $A_i = A_{i-1} + r_i \ (r_i < A_{i-1})$，有关系 $A_n = A_1 + \sum r_i = A_1 + K$。

也就是说，在能构造出的情况下 $A_1$ 越小越好。

在 $N$ 一定的情况下，$A_1$ 越大，能够构造的 $K$ 就越大，具有单调性可以二分。

单个测试点时间复杂度 $O(N \log K)$。

## 注意事项

- 精细计算 $A_1$ 的可能最大取值，当 $N=2$ 时，$A_1=K+1$ 是最小满足条件的值，所以二分上界取 $K+1$ 或者 $10^9+1$ 即可，一定不能只取到 $10^9$！
- 部分运算可能会超过 `int` 范围，需要 `long long`。

## 代码

```cpp
//the code is from chenjh
#include<cstdio>
#include<algorithm>
using namespace std;
typedef long long LL;
int n,k;
LL check(LL x){
	LL ret=0;
	for(int i=2;i<=n;i++){
		ret+=x-1,x+=x-1;//最大限度构造。
		if(ret>=k) return ret;//当前的构造方案已经能够胜任 K 的任务，直接返回。
	}
	return ret;
}
void solve(){
	scanf("%d%d",&n,&k);
	int l=2,r=k+1;
	for(int mid;l<r;) check(mid=(l+r)>>1)>=k?r=mid:l=mid+1;//对 A1 进行二分。
	printf("%d ",l);
	for(int i=2,d;i<=n;i++)
		d=min(l-1,k),printf("%d ",l+=d),k-=d;//最大限度超过 K，取最小值，避免超过范围。
	putchar('\n');
}
int main(){
	int T;scanf("%d",&T);
	while(T--) solve();
	return 0;
}
```

---

### 题解 9：arc208b

- 作者：__Inv_day_in_R__（UID 774202）
- 发布时间：2025-10-14 11:28
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/70dgle2d

首先证明每组相邻两项相除商为 $1$ 是最优的。

假设当前最优解中存在 $i$ 使得 $2A_i\le A_{i+1}$，设 $j$ 为满足条件的 $i$ 中最小的一个，$A_{j+1}\equiv k\pmod {A_j}$（其中 $k<A_j$），不难发现前 $j$ 个数同时加上 $A_{j+1}-k-A_j$ 后总权值不变，那么经过有限次数的操作后，必然能得到一组 $A_n$ 与原来相同的解，且相邻两项相除商为 $1$。

不难看出此时相邻两项的权值为它们的差，故总权值为 $A_n-A_1=K$，为了使 $A_n$ 最小，只需 $A_1$ 最小即可，直接二分 $A_1$，每次构造 $A_{i+1}=2A_i-1$ 直到满足条件。具体构造见代码：

```cpp
int n,k;
vector<int>ans;
bool check(int st){
	ans.resize(n);
	ans[0]=st;
	int cnt=0;
	for(int i=1;i<n;i++){
	    if(cnt<k){
			ans[i]=ans[i-1]*2-1;
			cnt+=ans[i-1]-1;
		}
		else if(cnt==k)ans[i]=ans[i-1];
		if(cnt>k){
			int tmp=cnt-k;
			ans[i]-=tmp;
			cnt-=tmp;
		}
	}
	return cnt==k;
}
void solve(){
	cin>>n>>k;
	int l=2,r=2e9;//这里有个坑点，r只取1e9会炸
	while(l<r){
		int mid=(l+r)>>1;
		if(check(mid))r=mid;
		else l=mid+1;
	}
	check(l);
	cout<<ans<<endl;
}
```

---

### 题解 10：题解：AT_arc208_b [ARC208B] Sum of Mod

- 作者：NanakoCodamorTulip（UID 803885）
- 发布时间：2026-06-20 20:18
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ibdqeu4a

我觉得这题 >>>>> T1，评绿极其不合理，而且感觉官解证明根本不是人能想出来的。\
下面给出一种个人认为比较自然做法：\
首先我们假设 $A_1$ 已知。\
令 $A_{i+1}=q_iA_i+r_i$，则 $\sum r=k$。\
那么想让 $A_n$ 最小，即让所有 $q_i$ 取 $1$，那么带入可得 $A_N=A_1+\sum r_i=A_1+k$。\
但是这么做你会发现是错的，因为取模 $r_i<A_i$，所以有可能 $\sum r\le(\sum\limits_{i=1}^{N-1} A_i)-N+1<k$。\
于是此时不得不存在 $q_i>1$。\
在后面每次的 $r_i$ 都必然被前面的 $q$ 增加，所以让 $q_1$ 乘，能构造出最大的 $\sum r$。\
同时易证，$A_N$ 取得下界 $q_1A_1+K$。\
那么最小化这个 $q_1A_1+K$。\
若你已知 $A_2$，则显然有：
$$K= r_1 + (A_2 - 1)(2^{N-2} - 1)$$
可以得到：
$$q_1 = \max\left(1, \left\lceil \frac{K - (A_1 - 1) - C(A_1 - 2)}{C \cdot A_1} \right\rceil \right)$$
$$C = 2^{N-2} - 1$$
接下来证明若有最优解一定 $q_1=1$，这个结论可以从简单代数推导中得出：\
我们要最小化 $A_1 \cdot \max \left( 1, \left\lceil \frac{K - (C+1)A_1 + 2C + 1}{C A_1} \right\rceil \right)$

**① 当 $\max$ 取 $1$ 时**


$$K - (C+1)A_1 + 2C + 1 < C A_1$$

$$K + 2C + 1 < (2C+1)A_1$$

$$\frac{K+2C+1}{2C+1} < A_1$$

$$\min = \left\lceil \frac{K+2C+1}{2C+1} \right\rceil$$

**② 当 $\max>1$ 时**
设 $q = \left\lceil \frac{K - (C+1)A_1 + 2C + 1}{C A_1} \right\rceil \geqslant \frac{K - (C+1)A_1 + 2C + 1}{C A_1}$

$$C A_1 q \geqslant K - (C+1)A_1 + 2C + 1$$

$$A_1(C q + C + 1) \geqslant K + 2C + 1$$

$$A_1 \geqslant \frac{K+2C+1}{C q + C + 1}$$

代入原式得：
$$原式 \geqslant \frac{K+2C+1}{C q + C + 1} \cdot q = \frac{K+2C+1}{C + \frac{C+1}{q}}$$

$$\because C + \frac{C+1}{q} < 2C + 1$$

$$\therefore \frac{K+2C+1}{C + \frac{C+1}{q}} > \frac{K+2C+1}{2C+1}$$
综上有：
$$\min = \left\lceil \frac{K+2C+1}{2C+1} \right\rceil = \left\lceil \frac{K}{2C+1} \right\rceil + 1$$
注意计算 $a_1$ 的时候别爆 `long long`，代码是简单的。

```cpp
#include<bits/stdc++.h>
#define F(x,l,r) for(int x=(l);x<=(r);x++)
#define D(x,r,l) for(int x=(r);x>=(l);x--)
#define int long long
using namespace std;
int rd();template<typename...T>void rd(T&...t);
void sol(){
	int n=rd(),k=rd();
	int ll=1ll<<(n-1),a=(n>31?2:(k+ll-2)/(ll-1)+1);
	F(i,1,n){
		printf("%lld ",a);
		int r=min(k,a-1);
		k-=r,a+=r;
	}
	putchar('\n');
}
signed main(){
	int T=rd();
	while(T--)sol();
}
int rd(){
    int x=0,f=1,ch=getchar();
    while(ch!=EOF&&!isdigit(ch))f=ch=='-'?-1:f,ch=getchar();
    if(ch==EOF)return 0;
    while(isdigit(ch))x=x*10+ch-'0',ch=getchar();
    return x*f;
}
template<typename...T>void rd(T&...t){
	int _rd[]={(t=rd(),0)...};(void)_rd;
}
```

---

### 题解 11：AT_arc208_b [ARC208B] Sum of Mod 题解

- 作者：chenzhiyv（UID 594318）
- 发布时间：2025-10-22 09:42
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/8dxwuh6u

AT\_arc208\_b \[ARC208B] Sum of Mod 题解

## 前言

讲一种不用二分 $a_1$ 的做法

## 解法

为了方便描述，记题目中的式子的值为 $sum$。

首先，因为取模，差最大为 $a_{i-1}-1$，所以我们要让 $a_n$ 尽量小，就要最小化前面的值，所以每次 $a_i$ 取 $a_{i-1}-1+a_{i-1}$ 即 $2 \times a_{i-1} -1$ 时最优。当后面 $sum$ 的值等于 $k$ 时，令后面全部相等即可。

考虑现在 $a_1$ 取什么值，当 $a_1$ 为 $1$ 时，$1$ 于后面任何数都没有贡献，还占了一个位置，一定不优，所以 $a_1$ 取 $2$。但是这样可能一因为长度限制而凑不够 $k$，所以开始调整 $a_1$ 的取值。

当 $a_1$ 等于 $2$ 时，序列为 $2,3,5,9,\dots$，$sum=(3-2)+(5-3)+(9-5)+\dots = 1+2+4+\dots=2^{n+1}-1$，$n$ 为这一串累加的长度。

当 $a_1$ 为 $3$ 时，序列为 $3,5,9,17,\dots$，$sum'=(5-3)+(9-5)+(17-9)+\dots=2+4+8+\dots =2 \times sum$。

同理，当 $a_i$ 为 $4$ 时，$sum''=3 \times sum$。

所以 $a_1=\lceil \frac {k}{sum} \rceil +1$。
后面正常构造即可。

## 代码

```cpp
#include<bits/stdc++.h>
#include<bits/stdc++.h>
namespace fast_IO {
#define IOSIZE 1000000
	char ibuf[IOSIZE], obuf[IOSIZE], *p1 = ibuf, *p2 = ibuf, *p3 = obuf;
#define getchar() ((p1==p2)and(p2=(p1=ibuf)+fread(ibuf,1,IOSIZE,stdin),p1==p2)?(EOF):(*p1++))
#define putchar(x) ((p3==obuf+IOSIZE)&&(fwrite(obuf,p3-obuf,1,stdout),p3=obuf),*p3++=x)
#define isdigit(ch) (ch>47&&ch<58)
#define isspace(ch) (ch<33)
	template<typename T> inline T read() { T s = 0; int w = 1; char ch; while (ch = getchar(), !isdigit(ch) and (ch != EOF)) if (ch == '-') w = -1; if (ch == EOF) return false; while (isdigit(ch)) s = s * 10 + ch - 48, ch = getchar(); return s * w; }
	template<typename T> inline bool read(T &s) { s = 0; int w = 1; char ch; while (ch = getchar(), !isdigit(ch) and (ch != EOF)) if (ch == '-') w = -1; if (ch == EOF) return false; while (isdigit(ch)) s = s * 10 + ch - 48, ch = getchar(); return s *= w, true; }
	template<typename T> inline void print(T x) { if (x < 0) putchar('-'), x = -x; if (x > 9) print(x / 10); putchar(x % 10 + 48); }
	inline bool read(char &s) { while (s = getchar(), isspace(s)); return true; }
	inline bool read(char *s) { char ch; while (ch = getchar(), isspace(ch)); if (ch == EOF) return false; while (!isspace(ch)) *s++ = ch, ch = getchar(); *s = '\000'; return true; }
	inline void print(char x) { putchar(x); }
	inline void print(char *x) { while (*x) putchar(*x++); }
	inline void print(const char *x) { for (int i = 0; x[i]; i++) putchar(x[i]); }
	inline bool read(std::string& s) { s = ""; char ch; while (ch = getchar(), isspace(ch)); if (ch == EOF) return false; while (!isspace(ch)) s += ch, ch = getchar(); return true; }
	inline void print(std::string x) { for (int i = 0, n = x.size(); i < n; i++) putchar(x[i]); }
	inline bool read(bool &b) { char ch; while(ch=getchar(), isspace(ch)); b=ch^48; return true; }
	inline void print(bool b) { putchar(b+48); }
	template<typename T, typename... T1> inline int read(T& a, T1&... other) { return read(a) + read(other...); }
	template<typename T, typename... T1> inline void print(T a, T1... other) { print(a), print(other...); }
	struct Fast_IO { ~Fast_IO() { fwrite(obuf, p3 - obuf, 1, stdout); } } io;
	template<typename T> Fast_IO& operator >> (Fast_IO &io, T &b) { return read(b), io; }
	template<typename T> Fast_IO& operator << (Fast_IO &io, T b) { return print(b), io; }
#define cout io
#define cin io
#define endl '\n'
} using namespace fast_IO;
using namespace std;
#define int long long
const int N=2e5+10;
int n,k;
int a[N];
void init()
{
	for(int i=1;i<=n;i++)
		a[i]=0;
}
void solve()
{
	cin>>n>>k;
	init();
	int d=2;
	if(n<=31)
	{
		int sum=pow(2,n-1)-1;
		d=max(2ll,(int)ceil((double)k/(double)sum)+1);
	}
	a[1]=d;
	for(int i=2;i<=n;i++)
	{
		if(k>=a[i-1]-1)
		{
			if(a[i-1]==1)
				a[i]=a[i-1]*2;
			else
				a[i]=a[i-1]*2-1;
			k-=(a[i-1]-1);
		}
		else
		{
			a[i]=a[i-1]+k;
			k=0;
		}
	}
	for(int i=1;i<=n;i++)
		cout<<a[i]<<" ";
	cout<<endl;
}
signed main()
{
	int T;
	cin>>T;
	while(T--)
		solve();
	return 0;
}
```

---

### 题解 12：题解：AT_arc208_b [ARC208B] Sum of Mod

- 作者：Crazyouth（UID 766339）
- 发布时间：2025-10-20 09:34
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/2imd5fx7

## 分析

~~整场 arc 唯一一道我会证明我的做法的题目。~~

提供一个 $O(n)$ 做法。我们考虑 $k=2$，必然会构造出 $n+1$ 和 $2n+1$，这个自证不难。这启示我们把序列首项设为 $x+1$，那么我们希望尽可能地吃到余数的加成，自然第二项就是 $2x+1$，第三项就是 $4x+1$，以此类推，第 $m$ 项就是 $2^{m-1}x+1$，所以当我们的 $m$ 大到 $O(\log n)$ 级别的时候就可以凑出余数为 $n$ 了，后面全部放相同的数凑够 $k$ 个即可。所以现在目标是找到 $k$ 比较小的时候 $x$ 要有多大，此时将 $m=k$ 代入可得这些余数的和是 
$$
\begin{aligned}
 (2x+1)-(x+1)+(4x+1)-(2x+1)+\cdots+(2^{m-1}x+1)-(2^{m-2}x+1)&=
 (2^{m-1}x+1)-(x+1)\\
 &=(2^{m-1}-1)x\\
 
 \end{aligned}
$$
由于这个值需小于等于 $n$ 且最大，不妨令 $m$ 加上 $1$ 变成求这个式子大于 $n$，则 $x>\lfloor\frac{n}{2^{k-1}-1}\rfloor$，之后我们把最后一项减小到总和刚好是 $n$ 即可，~~复杂度瓶颈在输出~~。

## AC Code

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
void solve()
{
	int n,k;
	cin>>n>>k;
	int x;
	if(n>30) x=1;
	else x=(k+(1<<n-1)-2)/((1<<n-1)-1);
	vector<int> ans;
	int now=0;
	ans.push_back(x+1);
	x<<=1;
	while(now+(x>>1)<k)
	{
		ans.push_back(x+1);
		now+=(x>>1);
		x<<=1;
	}
	int lst=ans[ans.size()-1]+k-now;
	ans.push_back(ans[ans.size()-1]+k-now);
	while(ans.size()<n) ans.push_back(lst);
	for(auto i:ans) cout<<i<<' ';
	cout<<'\n';
}
signed main()
{
	int t;
	cin>>t;
	while(t--) solve();
}
```

---

### 题解 13：题解：AT_arc208_b [ARC208B] Sum of Mod

- 作者：Unac_Zhou（UID 642011）
- 发布时间：2025-10-17 15:40
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/s7s46lhv

几分钟就会了，个人难度远小于 A。

~~就切了 B 还是在 20:36 rating 还涨，菜。~~

猜测 $2a_i>a_{i+1}$，否则贡献不变，且 $a_{i+1}$ 更大。
:::info[证明]
反过来考虑。

$a_i→a_{i+1}-(a_{i+1}\space mod\space a_i)$。
:::
此时 $k=a_n-a_1$。

根据上面的关系式，只有 $a_1$ 无法处理。由于 $a_{i+1}$ 可以任取，先考虑 $k$ 最大是都少。

对于 $a_1$，以 $a_{i+1}=2a_i-1$ 构造后 $a_n=x$。

容易发现当且仅当 $x\ge k$ 可以构造出 $a_n-a_1=k$。具体地，$2a_i-1-a_i\ge k$ 时，$a_{i+1}→a_1+k$，$a_{i+1}$ 与后面的 $a_j$ 全部相等即可。

然后考虑 $a_1$。显然 $x$ 相对于 $a_1$ 单调，二分 $a_1$ 暴力构造 $a$ 即可。

---

### 题解 14：题解：AT_arc208_b [ARC208B] Sum of Mod

- 作者：SFlyAer（UID 489890）
- 发布时间：2025-10-16 08:00
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/tk3rnuhh

二分答案。对于 $a_n=x$，显然最终 $\sum \bmod$ 可以到 $x-2$，现在的问题是，长度够不够。对于 $a_i=x$，构造 $a_{i-1}$ 使得可以减最多即可。那么就是 $\frac{a_i}{2}+1$（下取整）。

---

### 题解 15：题解：AT_arc208_b [ARC208B] Sum of Mod

- 作者：沉石鱼惊旋（UID 516346）
- 发布时间：2025-10-16 11:13
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/cvtix65x

首先设 $a_{i+1}=k_ia_i+r_i$，我们就是有 $\sum r_i=K$。此时显然 $k_i$ 都取 $1$ 是不劣的，考虑调整法即可。

那么我们发现，$a_1$ 越大其实越有机会成功构造。因为每一次 $r_i\lt a_i$，你大了的话一步可以叠很多，很快就到 $K$ 了。这个单调性显然，所以我们不妨二分 $a_1$。然后每次 $r_i=\min\{K,a_i-1\}$，再把 $K$ 减掉 $r_i$，模拟这个过程即可。

---

