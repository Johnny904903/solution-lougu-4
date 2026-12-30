# AT_abc337_f [ABC337F] Usual Color Ball Problems

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc337_f

## 题目描述

### 题目翻译

你现在手上有 $n$ 个排成一列的球、 $m$ 个盒子。每个球有一种颜色。

现在你需要对于每个 $0\le x< n$，执行以下操作：

1. 将第一个球移动至序列末尾。该操作将执行 $x$ 次。
2. 从前往后处理每个球，假设当前球的颜色为 $c$。具体地，我们通过以下步骤来把球放到盒子里：
> 1. 如果存在一个非空盒子 $y$，这个盒子里的所有球颜色为 $c$ 并且这个盒子里球的个数小于 $k$，你应当将球放入 $y$ 号盒子中。
>2. 如果不存在 (1) 中所述情况，但是存在一个盒子为空，你应当将球放进一个空盒子里。
> 3. 如果不存在 (1)、(2) 中所述情况，你应当将这个球吃掉。

3. 当序列中没有球之后（所有球都被放进盒子里或吃掉后），输出**盒子里**的球的数量。

询问之间互不影响，所有盒子一开始都是空的。

## 输入格式

第一行三个正整数 $n,m,k$，含义如题所示。

接下来一行 $n$ 个正整数 $c_i$ 表示序列中第 $i$ 个球的颜色。

## 输出格式

对于每个 $0\le x<n$ 输出一行一个数，表示整个小球序列经过操作之后的答案。

## 样例

### 样例输入 #1

```text
7 2 2
1 2 3 5 2 5 4
```

### 样例输出 #1

```text
3
3
3
4
4
3
2
```

### 样例输入 #2

```text
20 5 4
20 2 20 2 7 3 11 20 3 8 7 9 1 11 8 20 2 18 11 18
```

### 样例输出 #2

```text
14
14
14
14
13
13
13
11
8
9
9
11
13
14
14
14
14
14
14
13
```

## 题解（共 7 篇，已抓取 7 篇）

### 题解 1：ABC337F 题解

- 作者：yanhao40340（UID 674721）
- 发布时间：2024-01-21 19:44
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/4x23edcn

F>G。纪念一下做出来的 F。

## 分析

题意描述得很复杂，建议先手玩样例来理解题意。

大体思路：破环成链。每次放入新的盒子时计算并累加该盒子对答案的贡献，一直加到盒子用完。然后删去开头的数的贡献，并重复上述过程。

接下来分析实现方法。

因为每个盒子都只能装同一种数，所以我们考虑求出每个盒子装的数及个数。

按顺序从前往后扫过去，如果这个数没有出现过或者装这个数的盒子已经装满了，那么就需要用一个新的盒子。

那么我们记录盒子中出现的数及其个数。如果扫到一个出现次数为 $x$，且 $x  \equiv 1 \pmod k$，就说明需要开一个新盒子。

以上操作可以知道盒子里装了哪些数。接下来就需要求出每种数的个数。

显然，对于一个数 $x$，若其出现次数为 $y$，有 $z$ 个盒子装了这个数，那么它在盒子中出现的次数即为 $\min(y,kz)$。

可以发现，一个数的出现次数只和该数的总数量 $s$ 与该数已经被加入盒中的数量 $t$ 有关，因此我们可以在加入数时直接计算此数新增加的次数 $\min(k,s-t)$。

这样我们就解决了末尾增加的问题，接下来要解决在开头删除的问题。

容易发现，当开头的数在盒子中的个数 $x \equiv 1 \pmod k$，那么就一定有其中一个数是单独装在一个盒子中。此时如果将这个数删去，就可以少用一个盒子。因此我们同样也可以直接在一轮答案统计完后删除开头，并更新当前数据。

时间复杂度：$\Theta(n)$。

## 代码

代码很短（ABC 特色），建议自己敲。已省略快读快输。

```cpp
#include <iostream>
using namespace std;
const int maxn=2e5+5;
int cnt[maxn],a[maxn<<1],f[maxn];
int main(){
	int n=read(),m=read(),k=read();
	for (int i=1;i<=n;++i) a[i]=read(),++f[a[i]],a[n+i]=a[i];
	int now=0,tmp=1,ans=0;
	for (int i=1;i<=n;++i){
		for (;now<m&&tmp<i+n;++tmp){
			++cnt[a[tmp]];
			if ((cnt[a[tmp]]-1)%k==0) // 写成这个样子是防止 k=1 的情况
            ++now,ans+=min(f[a[tmp]]-(cnt[a[tmp]]-1),k);
		}
		write(ans);putchar(10);
		--cnt[a[i]];
		if (cnt[a[i]]%k==0) --now,ans-=min(f[a[i]]-cnt[a[i]],k);
	}
	return 0;
}
```

---

Update on 2024/2/1：补充了删除开头的解释。特别鸣谢 [spards](https://www.luogu.com.cn/user/400072) 大佬对本题解提出的建议。

---

### 题解 2：题解：AT_abc337_f [ABC337F] Usual Color Ball Problems

- 作者：zyl773858631（UID 350516）
- 发布时间：2026-06-22 11:47
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/ljibf2k1

不错的双指针综合题！

## 题意分析

给定长度为 $n$ 的环形序列 $c_1,\dots,c_n$，每个元素值范围是 $[0,n)$，给定参数 $m,k$，对于每一个 $i\in [1,n]$，求从 $c_i$ 开始尝试将数字放入分组，规则如下：
- 若前面已有相同数的分组，且该分组内数字数量不足 $k$ 个，则将该数放入该分组
- 否则如果当前分组数量小于 $m$，若放入一个新的分组
- 否则，忽略这个数

问有多少个数字会被加入分组。

## 边界情况

显然，$k=1$ 时，不管以哪个位置开始，加入分组的数的个数一定为 $\min(n,m)$，可以先特判输出。

## 基本思路

显然对于环形问题，可以先考虑周期延拓，将序列扩展为长度为 $2n$ 的序列 $c_1,\dots,c_n,c_{n+1},\dots c_{2n}$，然后可以用双指针在序列上遍历和判断。

## 分析尝试

先考虑用固定的滑动窗口尝试求解，先求解出区间 $[1,n]$ 的答案，然后每次将窗口往后移动，算出新的答案。

我们需要考虑窗口滑动时，丢弃的数与新增的数对答案的影响。但这个思路有个问题，当窗口滑动时，第一个数被丢弃，有可能造成中间被选的数也被丢弃，例如对于 $n=6,m=2,k=2$ 的情况下，原序列为 `0 1 1 2 2 0`，延拓后为 `0 1 1 2 2 0 0 1 1 2 2 0`，初始窗口为 `[0 1 1 2 2 0] 0 1 1 2 2 0`，显然选入分组的数为两个 `0` 和两个 `1`；但当窗口向后滑动变为：`0 [1 1 2 2 0 0] 1 1 2 2 0`，此时第一个 `0` 被丢弃后，选入分组的数应该是两个 `1` 和两个 `2`，即后面的 `0` 也被丢弃了。

因此采用这样的滑动窗口的思路，需要维护每一种数进入分组的下标，以及丢弃的数中，进入分组的下标，当然可以借助 `map` 或 `set` 完成维护，但较为繁琐。

## 突破点

实际上，窗口滑动时导致原来的分组被丢弃的情况只可能会发生在离开窗口的数字仅在开头只有一个的情况，故双指针只需要维护到刚刚好完成 $m$ 个分组的情况，至于后面的数，若存在分组未满的数，就可以加入。

那么分组未满的情况下，到底有多少个数可以加入呢？很简单，根据该数字占用的分组数量可以计算得到。对于 $x$，若其占用的分组数量为 $p$ 个，则放入分组的 $x$ 最多有 $p\cdot k$ 个；当然如果 $x$ 不够多，放入分组的数量就是全部的 $x$。设 $x$ 的个数为 $all[x]$，则能被放入分组的 $x$ 有 $\min(p\cdot k,all[x])$ 个。

到这里，问题就简单了。双指针只需要维护前面刚好装满 $m$ 个分组的情况，每次将一个数加入分组，或者离开滑动窗口时，动态更新加入的数或离开的数对答案的贡献，这些操作可以用计数数组来实现，整体算法复杂度为 $\Theta(n)$。

还有个小细节，在加入或删除数字时，什么时候分组会发生变化呢？

设分组内的数字 $x$ 的个数为 $cur[x]$：
- 插入后，若 $cur[x]\mod k=1$，则说明新开一组
- 删除后，若 $k\mid cur[x]$，则说明删除了一组

参考代码如下（纯手工打造版本）：

```cpp
#include<cstdio>
template<typename T>const T & min(const T &x, const T &y){ return x < y ? x : y; }
int main(){
    int n, m, k;
    scanf("%d%d%d", &n, &m, &k);
    if(k == 1){
        for(int i = 1; i <= n; i++) printf("%d\n", n - m);
        return 0;
    }
    int *a = new int[2 * n + 5], *cur = new int[n + 5]{};
    int *dish = new int[n + 5]{}, *all = new int[n + 5]{};
    /*
    a：原始序列
    cur：cur[i]表示双指针区间范围中，i有多少个
    dish：dish[i]表示在双指针区间范围中，i有多少组
    all：all[i]表示整个序列中，i的个数
    */
    for(int i = 1; i <= n; i++) scanf("%d", a + i), a[i + n] = a[i], ++all[a[i]];
    int ans = 0;
    for(int i = 1, j = 1, u = 0; i <= n; i++){
    // 双指针采用左闭右开区间描述：[i, j)
    // u表示当前双指针区间内已有分组数
        while(j <= i + n && u < m){
            // 分组数量不足m，可以放心插入a[j]
            ans -= min(all[a[j]], dish[a[j]] * k); // 先去掉插入a[j]前对答案的贡献
            if(++cur[a[j]] % k == 1) ++u, ++dish[a[j]];
            ans += min(all[a[j]], dish[a[j]] * k); // 再加上插入a[j]后对答案的贡献
            ++j;
        }
        printf("%d\n", ans); // 输出答案
        // a[i]要离开双指针区间范围，答案更新思路同上
        ans -= min(all[a[i]], dish[a[i]] * k);
        if(!--cur[a[i]]) --u, --dish[a[i]];
        ans += min(all[a[i]], dish[a[i]] * k);
    }
    return 0;
}
```

---

### 题解 3：题解：AT_abc337_f [ABC337F] Usual Color Ball Problems

- 作者：lx2009（UID 1569314）
- 发布时间：2025-10-19 19:52
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/s44zivkj

做 [YACS](https://iai.sh.cn/) 每日打卡题目做到了这道题。

显然这个操作过程相互之前具有很大的相似度，让我们想到先求出不操作的答案，然后后面的由前一个推导出来。

言而约之，找一个左端点是第 $i$ 次操作后的段头，右端点是满足区间里的颜色球都被填入箱子的最右边端点。

考虑加入操作，加入进去后有如下情况。

记颜色 $c_i$ 在考虑区间中的数量为 $s_{c_i}$。

那么如果 $k=1$ 或 $s_{c_i} \equiv k \pmod k$，那么一定有这个球要被放入一个新的箱子中，在合法即不空箱子数量不超过 $m$ 的情况下，有对答案的贡献为 $\min\{k,rest\}$，其中 $rest$ 表示剩下的相同颜色的没被放入箱子中的球。

反之不满足最初始条件或不合法，加入但不产生贡献或右端点不扩展。

再考虑删除操作，删除后有如下情况。

考虑考虑区间中的这个颜色的球的数量能够产生的最大贡献，考虑与原来这个颜色产生贡献的差值，减去即可。

这么说你们可能不太会懂，没事，代码时间到。

**Code:**

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define maxn 400001
int a[maxn]={0};
int cnt=0;
int n,m,k;
int sum[maxn]={0};
int s[maxn]={0};
int cost[maxn]={0};
int ans=0;
void add(int c){
	sum[c]++;
	if(sum[c]%k==1||k==1){
		cnt++,ans+=min(k,s[c]-cost[c]),cost[c]+=min(k,s[c]-cost[c]);
	}
	return;
}
void del(int c){
	sum[c]--;
	if(sum[c]%k==0)cnt--;
	if((sum[c]+k-1)/k*k<cost[c])ans-=(cost[c]-(sum[c]+k-1)/k*k),cost[c]=(sum[c]+k-1)/k*k;	
	return;
}
signed main(){
	scanf("%lld%lld%lld",&n,&m,&k);
	for(int i=1;i<=n;i++)scanf("%lld",&a[i]),a[i+n]=a[i],s[a[i]]++;
	int r=0;
	for(int i=1;i<=n;i++){
		while(r+1<=i+n-1&&(sum[a[r+1]]%k==0)+cnt<=m){
			r++; add(a[r]);	
		}
		printf("%lld\n",ans);
		del(a[i]);
	}
	return 0;
}
```

---

### 题解 4：题解：AT_abc337_f [ABC337F] Usual Color Ball Problems

- 作者：rzh01014（UID 776262）
- 发布时间：2025-11-25 16:15
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/mdrhmzbr

### 题目做法：
先按照题意模拟一遍，将球装进盒子中。  
对于某种颜色的球需加入空盒子有两种情况（当前有空盒子）。  
- 1.之前没有出现过该颜色的球。
- 2.之前出现过该颜色，但盒子已经被放满。  

即球是当前颜色的第 $xk+1$ 个，球才可能被放入一个新盒子。  
否则一定会放入最后一个相同颜色的盒子，直到放满为止，或是需要放入空盒子，但没有剩下的空盒子。  
我们考虑对每种颜色开桶数组，记录当前颜色的球在被加入的时候前面已经有多少个相同颜色的球。判断是否要放新的盒子。  
直接双指针记录左端点和恰好能放满 $m$ 个盒子的右端点，从左向右扫的时候维护当前的答案与盒子数量。  
时间复杂度为 $O(n)$。
### code：
```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int N=4e5+5;
int n,m,k,c[N],num[N],sum[N],cntt[N];
signed main() {
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>n>>m>>k;
	for(int i=1; i<=n; i++) cin>>c[i],num[c[i]]++,c[i+n]=c[i];
	int r=0,ans=0,cnt=0;
	if(k==1) {
		for(int i=1; i<=n; i++) cout<<m<<"\n";
		return 0;
	}
	for(int i=0; i<n; i++) {
		if(i!=0) {
			sum[c[i]]--;
			if(sum[c[i]]%k==0) cnt--,cntt[c[i]]--,ans-=min(num[c[i]],(cntt[c[i]]+1)*k)-cntt[c[i]]*k;
		}
		while(r<n+i&&cnt<m) {
			r++;
			sum[c[r]]++;
			if(sum[c[r]]%k==1) cnt++,cntt[c[r]]++,ans+=min(num[c[r]],cntt[c[r]]*k)-(cntt[c[r]]-1)*k;
		}
		cout<<ans<<"\n";
	}
	return 0;
}
```

---

### 题解 5：题解：AT_abc337_f [ABC337F] Usual Color Ball Problems

- 作者：Evaniscentia（UID 836759）
- 发布时间：2025-08-03 10:42
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/lwutpfda

[题目传送门](https://www.luogu.com.cn/problem/AT_abc337_f)。

## 思路

容易发现我们只需知道每个盒子装什么颜色的球即可（即使装球顺序不同答案也是相同的），不妨将原序列倍长，对于每个 $x$，我们求解的就是 $[x+1,x+n]$ 子序列的答案。

令 $f_{i,j}$ 表示颜色 $i$ 的球装进新的盒子里，之前已经有 $j$ 个颜色为 $i$ 的盒子，还能装多少个球，求这个是容易的，接下来直接双指针即可。

```cpp
#include <bits/stdc++.h>
#define ll long long
using namespace std;

const int Maxn=4e5+7;
int n,m,k;
int c[Maxn],b[Maxn];
vector<int>f[Maxn];

ll ans;
int col,cnt[Maxn],o[Maxn];

int main(){
    ios::sync_with_stdio(false);
    cin.tie(0), cout.tie(0);

    cin>>n>>m>>k;
    for(int i=1;i<=n;i++) cin>>c[i],c[i+n]=c[i],b[c[i]]++;

    for(int i=1;i<=n;i++){
        f[i].emplace_back(0);
        for(int j=1;j<=b[i]/k;j++) f[i].emplace_back(k);
        if(b[i]%k) f[i].emplace_back(b[i]%k);
    }
    int r=0;
    for(int l=1;l<=n;l++){
        while(col<m and r<l+n-1){
            ++r;
            if(cnt[c[r]]%k==0){
                col++; o[c[r]]++;
                ans+=f[c[r]][o[c[r]]];
            } 
            cnt[c[r]]++;
        }
        cout<<ans<<"\n";

        cnt[c[l]]--;
        if(cnt[c[l]]%k==0){
            col--; ans-=f[c[l]][o[c[l]]];
            o[c[l]]--;
        }
    }

    return 0;
}
```

---

### 题解 6：AT_abc337_f ABC337F] Usual Color Ball Problems

- 作者：Zi_Gao（UID 554698）
- 发布时间：2024-01-29 20:33
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/bqiaq2mm

## 前言

F 居然比 G 难，考场上做完 F 就没时间了，亏大了。但是这场 0 伤通过 A 到 F 还是挺开心的。

## 正文

### 0x00 分析题目

一个基础的观察是，一个盒子里面只有一种颜色的球。继续观察发现这个第一步把球往后放的操作其实就是把球围成一个圈，从不同的地方断开进行操作。于是可以经典操作，断链成环，这样就只需要解决从每个点开始的一段长度为 $n$ 的区间内会发生的事情了。考虑用滑动窗口的方法解决，我这里使用的是从后向前滑动，维护所有盒子的第一个球的下标，以及每种颜色被放入盒子的球的下标。并且可以知道，同一个颜色的球肯定是某个前缀可以放进去，后面都没有放进去。若现在在序列开头加入了一个球，分类讨论一下：

1. 之前这个颜色的球每个都放入了某个盒子中。

   那么在序列开头加入这个颜色的球，肯定还是会有限处理这个颜色的球，相当于把这个的分配方案向前平移了一段，所以这个颜色的球放入的方案不会发生变化，仍然会每个球都能放入某个盒子中，并且弹出最后一个这个颜色的球。但是对于其他颜色的球会不会有影响呢？答案是不会的，正如前文所说这样的情况是在平移这个颜色放入方案，那么其他球并不会被影响到。

2. 之前并不是所有这个颜色的球都放入了盒子中。

   显然这时所有放这个颜色球的盒子都已经装满了，在序列开头加入，必定会优先处理这个颜色，新开一个盒子往里面放。但是与上面一种情况不同的是，这种情况会对其他球的分配方案造成影响，若当前用的盒子超出了限制，自然会导致最后一个开的盒子被踢出去。

### 0x01 代码实现

用一个 `set` 和 $n$ 个 `deque` 实现，分别维护全局每个盒子的第一个球的下标和每种颜色放入盒子的球的下标。

AC CODE

```cpp
#include<bits/stdc++.h>
#define int long long
// #define ONLINE_JUDGE
#define INPUT_DATA_TYPE int
#define OUTPUT_DATA_TYPE int
INPUT_DATA_TYPE read(){register INPUT_DATA_TYPE x=0;register char f=0,c=getchar();while(c<'0'||'9'<c)f=(c=='-'),c=getchar();while('0'<=c&&c<='9')x=(x<<3)+(x<<1)+(c&15),c=getchar();return f?-x:x;}void print(OUTPUT_DATA_TYPE x){if(x<0)x=-x,putchar('-');if(x>9)print(x/10);putchar(x%10^48);return;}

std::set<int> Q;//fir:col sec:id
std::deque<int> QCol[200010];

int cntBox[200010],C[400010],buc[200010],ans[200010];

signed main(){
	#ifndef ONLINE_JUDGE
	freopen("name.in", "r", stdin);
	freopen("name.out", "w", stdout);
	#endif

    register int i,col,res=0;
    int n=read();
    int m=read();
    int K=read();
    for(i=0;i<n;++i) C[i]=C[i+n]=read();
    if(m>=n){
        for(i=0;i<n;++i) print(n),putchar(' ');
        return 0;
    }
    for(i=n;i<n*2;++i){
        if(cntBox[C[i]]*K>=++buc[C[i]]) ++res;
        else if(Q.size()==m) ;
        else Q.insert(i),QCol[C[i]].push_back(i),++cntBox[C[i]],++res;
    }

    for(i=n-1;~i;--i){
        if(cntBox[C[i]]*K>=buc[C[i]]){
            Q.erase(QCol[C[i]].back()),QCol[C[i]].pop_back();
            Q.insert(i),QCol[C[i]].push_front(i);
        }else{
            res-=cntBox[C[i]]*K;
            Q.insert(i),QCol[C[i]].push_front(i),++cntBox[C[i]];
            res+=std::min(cntBox[C[i]]*K,buc[C[i]]);

            if(Q.size()>m){
                col=C[*std::prev(Q.end())],Q.erase(*std::prev(Q.end()));
                res-=std::min(buc[col],cntBox[col]*K);
                QCol[col].pop_back(),--cntBox[col];
                res+=std::min(buc[col],cntBox[col]*K);
            }
        }

        ans[i]=res;
    }

    for(i=0;i<n;++i) print(ans[i]),putchar('\n');

	#ifndef ONLINE_JUDGE
	fclose(stdin);
	fclose(stdout);
	#endif
    return 0;
}
```

---

### 题解 7：AT_abc337_f [ABC337F] Usual Color Ball Problems 题解

- 作者：ZnPdCo（UID 560700）
- 发布时间：2024-01-25 10:38
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/4nlpwmvc

我们破环成链，发现成为了一个区间问题，容易发现当左端点往右移动，合法的右端点一定是递增的。

所以我们可以做到 $O(n)$，分成多个 $k$ 为一组，右端点不断递增，当总盒子个数超过 $m$ 时，退出递增并输出答案，下次接着递增。

如何判断盒子个数？可以模 $k$，如果原本这个球在区间里的个数模 $k$ 等于 $0$，那么说明这是一个新盒子，盒子个数加一。如果删除后球在区间里的个数模 $k$ 等于 $0$，那么说明这个盒子空了，盒子个数减一。

```c++
/**
 * @file A.cpp 
 * @tag: #AtCoder#ABC#ABC336
 * @author: ZnPdCo
 * @date: 2023-12-23 13:55:50
 * @problem: https://atcoder.jp/contests/abc337/tasks/abc337_f
 **/
#include<bits/stdc++.h>
#include<vector>
#define ll long long
#define N 400010
using namespace std;
void print() {}
template<typename T, typename... Ts>
void print(const T& x, const Ts&... y) {
	cout << x << ' ';
	print(y...);
}
void input() {}
template<typename T, typename... Ts>
void input(T& x, Ts&... y) {
	cin >> x;
	input(y...);
}
ll n, m, k;
ll a[N];
ll type, ans;
ll cnt[N];
vector<ll> num[N];
ll top[N];
int main() {
	input(n, m, k);
	for(ll i = 1; i <= n; i++) {
		num[i].push_back(k);
	}
	for(ll i = 1; i <= n; i++) {
		input(a[i]);
		a[i+n] = a[i];
		if(num[a[i]].back() == k) num[a[i]].push_back(1);
		else {
			ll x = num[a[i]].back();
			num[a[i]].pop_back();
			num[a[i]].push_back(x+1);
		}
	}
	ll r = 1;
	for(ll l = 1; l <= n; l++) {
		while(r < 2*n) {
			if(cnt[a[r]] % k == 0) {
				type++;
				ans += num[a[r]][++top[a[r]]];
			}
			cnt[a[r]]++;
			if(type > m) break;
			r++;
		}
		if(r < 2*n) {
			cnt[a[r]]--;
			if(cnt[a[r]] % k == 0) {
				type--;
				ans -= num[a[r]][top[a[r]]--];
			}
		}
		
		
		
		print(ans);
		putchar('\n');
		
		
		cnt[a[l]]--;
		if(cnt[a[l]] % k == 0) {
			type--;
			ans -= num[a[l]][top[a[l]]--];
		}
	}
}
```

---

